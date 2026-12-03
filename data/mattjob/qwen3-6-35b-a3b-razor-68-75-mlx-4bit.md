# MattJob/Qwen3.6-35B-A3B-RAZOR-68.75-MLX-4bit

## Resumen

Qwen3.6-35B-A3B-RAZOR-68.75-MLX-4bit es una derivada experimental del modelo Qwen/Qwen3.6-35B-A3B, publicada por el usuario MattJob en Hugging Face. Se trata de un modelo vision-lenguaje (pipeline image-text-to-text) podado a nivel de expertos en estilo RAZOR y cuantizado a 4 bits en formato MLX para su ejecucion local en Apple Silicon. El modelo conserva 80 expertos enrutados por capa (de los 256 originales), 40 capas y un enrutamiento top-8, ademas de los expertos compartidos y el codificador visual.

El modelo no es una nueva version entrenada desde cero ni un ajuste de instrucciones: los pesos de los expertos retenidos se han extraido directamente del checkpoint base cuantizado de mlx-community, sin entrenamiento de recuperacion sobre respuestas de facturas. La seleccion de expertos se realizo con datos privados de calibracion de facturas, por lo que los indices retenidos son derivados de datos. El paquete MLX ocupa aproximadamente 7,98 GB en disco y el repositorio completo 17,0 GB.

Su relevancia practica es acotada y muy especifica: demuestra una tecnica de poda de expertos en MoE y ofrece un artefacto ejecutable en macOS sobre Apple Silicon para extraccion de campos de facturas a partir de imagenes. La evaluacion publicada es exploratoria, sobre 22 facturas privadas ya examinadas (36 paginas), y el propio autor advierte que no constituye una validacion de equivalencia de calidad ni de generalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con codificador visual; poda de expertos estilo RAZOR |
| Parametros totales | 12.946.838.896 (dato real del safetensors del paquete compacto) |
| Parametros activos | top-8 de 80 expertos enrutados por capa, mas expertos compartidos (no se publica el numero exacto de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX); existe un GGUF del mismo autor para otras plataformas |
| Idiomas soportados | no disponibles (la evaluacion se realizo sobre facturas en frances; el prompt incluido es en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con un codificador visual, orientado a tareas image-text-to-text. La derivada RAZOR reduce el numero de expertos enrutados por capa de 256 a 80, manteniendo 40 capas, enrutamiento top-8, los expertos compartidos y el codificador visual. Los pesos de los expertos retenidos se obtuvieron por rebanado (slicing) del checkpoint base ya cuantizado a 4 bits de mlx-community, sin entrenamiento de recuperacion sobre respuestas de facturas.

La seleccion de expertos se realizo con datos privados de calibracion de facturas, de modo que los indices retenidos dependen de esos datos. El cargador incluido (`loader.load_compact()`) restaura el enrutador completo de 256 expertos antes de seleccionar entre los retenidos, manteniendo la clase MoE original sin modificaciones. El autor advierte que la ruta generica `mlx_vlm.load()` no es la ruta evaluada y puede alterar el comportamiento de enrutamiento. Las dependencias estan fijadas en `uv.lock`: MLX 0.32.3, MLX-VLM 0.7.7 y una compilacion de MLX-LM fijada. No se documentan datos de entrenamiento adicionales, RLHF ni DPO para esta derivada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.6.
- Procesamiento de imagenes (image-text-to-text) mediante el codificador visual conservado.
- Extraccion de campos estructurados de imagenes de facturas: numero de documento, fecha de emision e importe neto final a pagar.
- Soporte de multiples imagenes por invocacion (varias paginas de un mismo documento) mediante el parametro `--image` repetido.
- Decodificacion libre con temperatura 0 y modo de razonamiento (thinking) desactivado en el lanzador incluido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion se limita a facturas en frances y el prompt de ejemplo es en ingles.

## Casos de uso

- Extraccion de campos de facturas en local sobre Apple Silicon: el modelo procesa imagenes de facturas y devuelve numero de documento, fecha e importe; encaja en flujos donde los documentos no pueden salir del dispositivo. El autor valida esta ruta con el cargador incluido.
- Digitalizacion de facturas y extractos de compra en frances: el artefacto se calibro y evaluo sobre una muestra de facturas francesas, por lo que es el escenario mas cercano a sus datos de referencia.
- Procesamiento por lotes de documentos multipagina: el lanzador acepta varias imagenes por invocacion, util para facturas con anexos o extractos de varias hojas.
- Prototipado de pipelines de extraccion documental con validacion posterior: dado que el JSON en bruto es fragil (5/22 respuestas cumplieron el contrato estricto), el modelo sirve como generador de borradores que una capa de parseo y validacion debe comprobar.
- Investigacion sobre poda de expertos en MoE: el paquete documenta la tecnica RAZOR, los indices retenidos y la configuracion de evaluacion, lo que permite reproducir y comparar el efecto de la poda frente al modelo completo.
- Despliegue en estaciones de trabajo macOS sin GPU dedicada: al ejecutarse con MLX sobre Apple Silicon, permite inferencia local de un modelo vision-lenguaje en equipos de sobremesa o portatiles de Apple.
- Evaluacion comparativa de cuantizaciones y formatos: el autor publica variantes MLX y GGUF, lo que facilita comparar comportamiento entre runtimes en el mismo dominio documental.

## Benchmarks y rendimiento

Evaluacion exploratoria sobre 22 facturas privadas ya examinadas (36 paginas) de un dominio especifico de facturas y extractos de compra en frances, con tres campos por documento. No es un conjunto de prueba independiente ni adjudicado por humanos; las referencias son anotaciones historicas del asistente. Decodificacion libre, temperatura 0, thinking desactivado, 192 tokens nuevos como maximo.

| Metrica | R80 MLX | Qwen3.6 completo MLX | Referencia Qwen3.8 27B |
|---|---:|---:|---:|
| Campos correctos | 58/66 | 58/66 | 60/66 |
| Numero de documento exacto | 15/22 | 14/22 | 16/22 |
| Fecha de emision exacta | 21/22 | 22/22 | 22/22 |
| Importe neto final exacto | 22/22 | 22/22 | 22/22 |
| Los tres valores correctos | 14/22 | 14/22 | 16/22 |

| Metrica adicional | R80 MLX |
|---|---:|
| Respuestas que cumplen el contrato JSON estricto | 5/22 |
| Contrato JSON estricto y los tres valores correctos | 5/22 |
| Cumplimiento JSON con decodificacion restringida (no habilitada en los lanzadores) | 22/22, con puntuacion de valores reducida a 46/66 |

El autor advierte que la tabla mide el artefacto MLX con su cargador incluido, no valida la calidad del GGUF ni establece latencias o minimos de memoria independientes del hardware, y que la muestra pequena no permite afirmar generalizacion a nuevos proveedores, maquetas o tipos de factura. La referencia Qwen3.8 usa el identificador `qwen3.8:27b-mtp-q4_K_M` con salidas archivadas reutilizadas.

## Requisitos de hardware

- Paquete MLX de aproximadamente 7,98 GB en disco; el repositorio completo ocupa 17,0 GB. El tamano del fichero de pesos no es un minimo de RAM.
- La inferencia requiere memoria adicional para imagenes, contexto y caches; el autor no publica un minimo de RAM ni de VRAM.
- Ejecucion validada en Apple Silicon con macOS, Python 3.12.13 y uv, con MLX 0.32.3 y MLX-VLM 0.7.7.
- Para llama.cpp Metal en Apple Silicon, Linux x86_64/ARM64 en CPU, NVIDIA CUDA, AMD Vulkan/ROCm y Windows nativo, el autor remite al repositorio GGUF separado.
- GPU recomendadas: no disponible. El artefacto esta pensado para Apple Silicon; no se documentan requisitos de VRAM para GPU NVIDIA o AMD.
- Opciones de despliegue: lanzador propio `run-mlx.py` sobre MLX; GGUF para llama.cpp y contenedores Docker en CPU.
- Latencia y throughput: no disponibles. El autor indica explicitamente que no se establecen latencias independientes del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-RAZOR-68.75-MLX-4bit | 12.946.838.896 (paquete compacto); 80 expertos por capa | no disponible | 58/66 campos correctos; 14/22 documentos con los tres valores | apache-2.0 | Hugging Face, MLX 4 bits |
| Qwen3.6-35B-A3B completo (MLX) | no disponible en la informacion; 256 expertos por capa | no disponible | 58/66 campos correctos; 14/22 documentos con los tres valores | apache-2.0 (modelo base) | Hugging Face, MLX |
| Qwen3.8 27B (referencia del autor) | 27B (segun identificador) | no disponible | 60/66 campos correctos; 16/22 documentos con los tres valores | no disponible | Referencia archivada `qwen3.8:27b-mtp-q4_K_M` |

La comparativa se limita a los modelos incluidos en la evaluacion del autor. No se dispone de datos para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La evaluacion se realizo sobre 22 facturas privadas ya examinadas, no sobre un conjunto de prueba independiente; no permite afirmar equivalencia de calidad ni generalizacion a nuevos proveedores, maquetas o tipos de factura.
- El JSON en bruto es fragil: solo 5 de 22 respuestas cumplieron el contrato estricto (claves exactas, valores string o null y formato de fecha e importe requerido). Las aplicaciones deben parsear y validar las salidas y gestionar los fallos.
- La decodificacion restringida probada elevo el cumplimiento JSON a 22/22 pero redujo la puntuacion de valores a 46/66, alterando a menudo el formato y la escala de los importes. No esta habilitada en los lanzadores.
- El modelo no es una nueva version ajustada por instrucciones; es una derivada podada sin entrenamiento de recuperacion, por lo que puede degradar tareas fuera del dominio de facturas.
- La seleccion de expertos uso datos privados de calibracion de facturas; excluir los documentos fuente no constituye una garantia formal de privacidad diferencial.
- Usar `mlx_vlm.load()` en lugar del cargador incluido puede alterar el comportamiento de enrutamiento; es necesario conservar `routing.json` y `routing.safetensors` junto a los cuatro shards del modelo.
- La etiqueta `35B-A3B` identifica el linaje del modelo base, no el numero de parametros del modelo compacto.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al ser una derivada del modelo base, hereda los sesgos y riesgos de este, no evaluados en la informacion disponible.
- Licencia apache-2.0, que permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Idiomas soportados no documentados; la validacion se limita al frances y el prompt de ejemplo esta en ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MattJob/Qwen3.6-35B-A3B-RAZOR-68.75-MLX-4bit
- Repositorio GGUF del mismo autor: https://huggingface.co/MattJob/Qwen3.6-35B-A3B-RAZOR-68.75-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Conversion MLX 4 bits del modelo base: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit

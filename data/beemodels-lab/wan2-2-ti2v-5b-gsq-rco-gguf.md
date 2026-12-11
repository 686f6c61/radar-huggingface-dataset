# beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO-GGUF

## Resumen

Wan2.2-TI2V-5B-GSQ-RCO-GGUF es una compresion experimental del modelo de difusion de video Wan2.2-TI2V-5B, publicado por el usuario beemodels-lab en Hugging Face. Se trata de un artefacto de investigacion, no de un lanzamiento oficial, cuyo objetivo es evaluar si las asignaciones discretas aprendidas y la asignacion de precision mixta mejoran el rendimiento de los modelos de difusion de video a baja anchura de bits.

El modelo base, Wan2.2-TI2V-5B, desarrollado por Wan-AI, es un modelo de difusion de video que acepta imagen y texto como entrada (pipeline image-text-to-video) y cuenta con 5.680.910.336 parametros totales. Esta version comprimida aplica dos tecnicas combinadas: RCO (asignacion de un ancho de bits por bloque DiT bajo un presupuesto medio exacto) y GSQ (cuantizacion con logits Gumbel-Softmax entrenados sobre desplazamientos locales de cada peso). El resultado es un modelo de 3,5 bits por peso (bpw) para el transformador de difusion (DiT), distribuido en formato GGUF.

La relevancia de esta ficha radica en que demuestra una via practica para reducir el coste de inferencia de modelos de difusion de video manteniendo la calidad por encima de una linea base de cuantizacion uniforme a 3 bits. El repositorio ocupa 9,7 GB y acumula 1.646 descargas, lo que indica interes en la comunidad por alternativas de compresion de modelos generativos de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video con transformer de difusion (DiT) y codificador de texto T5; pipeline image-text-to-video |
| Parametros totales | 5.680.910.336 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion mixta GSQ-RCO a 3,5 bpw para el DiT (15 bloques a 3 bits y 15 bloques a 4 bits); codificador T5 en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (DiT); se requiere ademas el encoder T5 q8_0 y el VAE de Wan2.2 en GGUF |

## Arquitectura y entrenamiento

El modelo base Wan2.2-TI2V-5B emplea una arquitectura de difusion para generacion de video condicionada por imagen y texto, con un transformer de difusion (DiT) como componente principal y un codificador de texto T5 para las condiciones textuales. La compresion aqui presentada no reentrena el modelo desde cero, sino que aplica un proceso de cuantizacion post-entrenamiento en dos fases.

La fase RCO asigna un ancho de bits por bloque del DiT bajo un presupuesto medio exacto: la asignacion final resulta en 15 bloques a 3 bits y 15 bloques a 4 bits, lo que da 3,5 bpw de media para el DiT. Segun la model card, esta asignacion funciona segun lo previsto y la calidad del modelo completo se mantiene muy por encima de una linea base de cuantizacion uniforme a 3 bits con el mismo presupuesto medio. La fase GSQ parte de una solucion GPTQ calculada a partir de estadisticas de Hessian de calibracion y despues entrena un vector de logits Gumbel-Softmax sobre desplazamientos locales para cada peso. Todos los pesos de un bloque se optimizan conjuntamente con el optimizador Lion, con un esquema de 22 pasos, temperatura de 2,0 a 0,15 y escala de logits de 100 a 320. La calibracion es sintetica y el esquema esta acortado, por lo que el autor advierte que el resultado debe leerse como de fidelidad reducida y no como la receta completa de entrenamiento de los articulos originales.

## Capacidades

- Generacion de video a partir de imagen y texto (image-text-to-video): el modelo toma una imagen de referencia y una descripcion textual para producir una secuencia de video.
- Difusion de video condicionada: sintetiza movimiento coherente a partir de la condicion visual y textual de entrada.
- Cuantizacion de bajo ancho de bits: el DiT opera a 3,5 bpw de media, lo que reduce el peso en disco y los requisitos de memoria frente al modelo original.
- Compatibilidad con stable-diffusion.cpp: la inferencia se realiza con esta herramienta usando el GGUF del DiT, el encoder T5 q8_0 y el VAE de Wan2.2 en GGUF.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento; se trata de un modelo generativo de video, no de un modelo de lenguaje conversacional.

## Casos de uso

- Prototipado de generacion de video en equipos con recursos limitados: al reducir el DiT a 3,5 bpw, el modelo permite experimentar con difusion de video en hardware mas modesto que el necesario para el modelo original de 5,68 mil millones de parametros.
- Investigacion en cuantizacion de modelos de difusion: el artefacto sirve para reproducir y comparar la asignacion mixta RCO y la cuantizacion GSQ frente a lineas base uniformes a 3 bits en tareas de video.
- Generacion de clips a partir de una imagen fija: util para crear animaciones o videos cortos a partir de una fotografia o ilustracion y una descripcion textual, por ejemplo en demostraciones de producto.
- Creacion de contenido para redes sociales y previsualizaciones: permite generar borradores de video a partir de imagenes existentes sin depender de servicios en la nube.
- Evaluacion de pipelines de inferencia con stable-diffusion.cpp: sirve para medir latencia y consumo de memoria del stack GGUF (DiT, T5 q8_0 y VAE) en distintas GPU.
- Docencia y formacion tecnica: adecuado para explicar tecnicas de cuantizacion post-entrenamiento (GPTQ, Gumbel-Softmax, Lion) sobre un modelo de difusion real.
- Pruebas de integracion en herramientas de escritorio: al ser GGUF y funcionar con stable-diffusion.cpp, puede integrarse en aplicaciones locales de generacion de video sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card unicamente indica, de forma cualitativa, que la asignacion RCO mantiene la calidad del modelo completo muy por encima de una linea base de cuantizacion uniforme a 3 bits con el mismo presupuesto medio, pero no se aportan cifras de metricas como FVD, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio ocupa 9,7 GB, lo que da una referencia del peso en disco del conjunto de pesos, pero no equivale a la VRAM necesaria en ejecucion, que depende de la resolucion, la longitud del video y el backend.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la reduccion a 3,5 bpw del DiT sugiere que el objetivo es acercar el modelo a hardware mas asequible, pero no se aportan datos de que quepa en modelos consumer concretos.
- Opciones de despliegue: stable-diffusion.cpp, usando el GGUF del DiT de este repositorio junto con el encoder T5 q8_0 y el VAE de Wan2.2 en GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de difusion de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-GSQ-RCO-GGUF (este modelo) | 5.680.910.336 | no disponible | GGUF, DiT a 3,5 bpw | Apache 2.0 | Hugging Face, 1.646 descargas |
| Wan-AI/Wan2.2-TI2V-5B (modelo base) | 5.680.910.336 | no disponible | safetensors (formato original) | Apache 2.0 (segun el modelo base) | Hugging Face |
| Linea base de cuantizacion uniforme a 3 bits | 5.680.910.336 (mismo modelo base) | no disponible | GGUF | Apache 2.0 | Referencia cualitativa en la model card, sin repositorio identificado |

No se dispone de datos de rendimiento cuantitativos para establecer una comparativa numerica con alternativas; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que es un resultado experimental y no un lanzamiento oficial; no debe tratarse como una version estable para produccion.
- Fidelidad reducida de la cuantizacion: la calibracion es sintetica y el esquema de entrenamiento esta acortado (22 pasos), por lo que el resultado no reproduce la receta completa de los articulos originales.
- Riesgo de degradacion de calidad: aunque la model card afirma que la calidad supera a una linea base uniforme a 3 bits, no se aportan metricas objetivas que cuantifiquen la perdida respecto al modelo original.
- Sesgos conocidos: no disponible; la informacion proporcionada no documenta sesgos del modelo base ni de la version cuantizada.
- Riesgo de alucinacion: no disponible de forma especifica; en modelos de difusion de video el riesgo se manifiesta como inconsistencias temporales o contenido no fiel a la condicion de entrada, pero no se documenta en la informacion disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el codificador de texto es T5, pero no se detalla la cobertura linguistica.
- Restricciones de licencia: la licencia es Apache 2.0, lo que en principio permite uso comercial, pero al ser un artefacto experimental conviene verificar la licencia del modelo base Wan-AI/Wan2.2-TI2V-5B antes de desplegarlo en produccion.
- Dependencia de un stack concreto: la inferencia esta pensada para stable-diffusion.cpp con el encoder T5 q8_0 y el VAE de Wan2.2 en GGUF; no se garantiza compatibilidad con otros backends.
- Sin datos de hardware ni latencia: no se puede planificar un despliegue en produccion sin mediciones propias de VRAM, latencia y throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beemodels-lab/Wan2.2-TI2V-5B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.

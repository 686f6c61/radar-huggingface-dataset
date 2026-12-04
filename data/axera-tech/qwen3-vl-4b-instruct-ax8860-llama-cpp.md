# AXERA-TECH/Qwen3-VL-4B-Instruct-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3-VL-4B-Instruct-AX8860-llama.cpp es una distribucion empaquetada del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, adaptada por Axera Semiconductor para ejecutarse sobre la NPU de cuatro nucleos del SoC AX8860 mediante llama.cpp. No se trata de un modelo entrenado desde cero, sino de una conversion y optimizacion de inferencia: el autor mantiene el codigo del modelo base y publica pesos GGUF junto con kernels compilados para el acelerador, scripts de ejecucion y utilidades de benchmark.

El paquete resuelve un problema de despliegue en el borde: permitir que un modelo vision-lenguaje de 4.400 millones de parametros funcione en hardware embebido con un consumo de memoria contenido (4.565 MB de CMM segun la model card) y una velocidad de decodificacion de aproximadamente 60 token/s. Para ello, la torre de lenguaje se cuantiza a NVFP4 (2,5 GB) mientras que el codificador visual se mantiene en BF16 (0,8 GB), y se proporcionan kernels especificos para las operaciones de prefill y decode sobre los cuatro nucleos de la NPU.

La relevancia actual radica en que demuestra la viabilidad de servir modelos multimodales con llamada a herramientas y comprension de imagenes en dispositivos de bajo consumo, con un servidor compatible con la API de OpenAI incluido en el paquete. El repositorio tiene un tamano de 3,6 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje + codificador visual ViT), base Qwen3-VL-4B-Instruct |
| Parametros totales | 4.411.424.509 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 9216 celdas por defecto, configurable con `CTX=<n>` |
| Tipos de cuantizacion | NVFP4 para la torre de lenguaje; BF16 para el codificador visual |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`qwen3vl4b-nvfp4.gguf`, `qwen3vl4b-mmproj-bf16.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un transformer multimodal que combina una torre de lenguaje con un codificador visual tipo ViT. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde a la documentacion del modelo base de Qwen, no incluida en la informacion proporcionada.

La innovacion tecnica de esta distribucion reside en la adaptacion al hardware AX8860: se incluyen tres kernels axmodel (ViT de cuatro nucleos, prefill de 256 filas y decode de una fila), una tabla de E/S y un manifest. El kernel de prefill esta fijado a 256 filas, por lo que debe mantenerse `-b 256 -ub 256`; los lotes mayores se reenvian desde el host por paginacion. Las imagenes se procesan con `--image-max-tokens 112 --mmproj-linear-pos`, parametros ya incluidos en `run.sh`. El servidor recomienda concurrencia uno (`-np 1`) porque una unica peticion ocupa los cuatro nucleos de la NPU.

## Capacidades

- Generacion de texto conversacional multturno, con plantilla de chat incluida (`chat_template.jinja`).
- Comprension de imagenes y respuesta texto-imagen (pipeline `image-text-to-text`), con codificador visual en BF16.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3-VL-4B-Instruct.
- Servidor compatible con la API de OpenAI, lo que facilita la integracion con clientes existentes.
- Ejecucion de utilidades de linea de comandos: `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-perplexity` y `llama-bench`.
- Capacidades multilingues: no disponibles en la informacion proporcionada, aunque la model card incluye ejemplos en chino e ingles.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Vision por computador en el borde: el modelo puede describir imagenes capturadas por camaras conectadas al AX8860, con un prefill de 63,2 ms para una peticion de 125 token que incluye 112 token de imagen, adecuado para inspeccion visual en tiempo real.
- Asistencia conversacional embebida: con una decodificacion de 60,2 token/s en prompt corto, el modelo puede mantener dialogos multi-turno fluidos en dispositivos sin GPU dedicada, usando el servidor compatible con OpenAI.
- Descripcion de imagenes para accesibilidad: integrado en kioscos o terminales, el modelo puede generar descripciones textuales de fotografias o documentos escaneados con la torre visual en BF16.
- Procesamiento de documentos con contexto medio: los 9216 token de contexto permiten analizar formularios, facturas o capturas de pantalla y extraer informacion estructurada en una sola pasada.
- Prototipado de aplicaciones multimodales en hardware Axera: el paquete incluye scripts de benchmark y muestras fijas (`bus.jpg`, `ppl_zh.txt`) que permiten validar latencia y perplexidad antes de desplegar en produccion.
- Servicio local de inferencia para entornos con requisitos de privacidad: al ejecutarse integramente en el SoC, los datos no salen del dispositivo, lo que encaja en escenarios de salud, industria o retail con normativas estrictas.
- Evaluacion comparativa de cuantizacion NVFP4: investigadores pueden reproducir las cifras de rendimiento con `sh bench.sh` y comparar el impacto de NVFP4 frente a otras precisiones en la misma placa.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a mediciones sobre la misma placa AX8860, con decodificacion voraz, `-b 256 -ub 256` y contexto de 9216 celdas, en SDK V0.9.0:

| Metrica | Valor |
|---|---|
| Carga del servidor | 7 s |
| Prefill corto (14 token) | 56,5 ms |
| Prefill largo (1592 token) | 432,3 ms (3682,7 token/s) |
| Decode texto, prompt corto | 60,2 token/s |
| Decode texto, prompt largo | 52,9 token/s |
| Peticion de imagen (125 token, 112 de imagen) | prefill 63,2 ms (1977,2 token/s), decode 60,6 token/s |
| Ocupacion de CMM | 4565 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: SoC Axera AX8860 con NPU de cuatro nucleos y runtime en `/opt/lib` (mediciones sobre SDK V0.9.0).
- Memoria: 4565 MB de CMM ocupados por el modelo cargado, segun la model card.
- Almacenamiento: repositorio de 3,6 GB; los pesos GGUF suman 3,3 GB (2,5 GB de lenguaje NVFP4 y 0,8 GB de vision BF16).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; esta distribucion esta compilada para aarch64 y la NPU del AX8860, no para CUDA.
- Despliegue: `llama-server`, `llama-cli`, `llama-completion`, `llama-mtmd-cli`, `llama-perplexity` y `llama-bench` incluidos en `bin/`, con enlaces estaticos a las bibliotecas del sistema de la placa.
- Concurrencia recomendada: `-np 1`, ya que una peticion utiliza los cuatro nucleos de la NPU.
- Latencia y throughput: ver tabla de benchmarks; el arranque del servidor tarda 7 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3-VL-4B-Instruct-AX8860-llama.cpp | 4.411.424.509 | 9216 celdas | GGUF NVFP4 + BF16, NPU AX8860 | apache-2.0 | Hugging Face, 33 descargas |
| Qwen/Qwen3-VL-4B-Instruct (modelo base) | 4.411.424.509 | no disponible en la informacion proporcionada | safetensors, GPU convencional | apache-2.0 | Hugging Face |
| Otros despliegues GGUF de Qwen3-VL-4B-Instruct | mismos parametros | depende de la configuracion de llama.cpp | GGUF, CPU/GPU | apache-2.0 | no disponible |

La comparativa con alternativas de otros fabricantes en el mismo segmento de 4B multimodales no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del hardware AX8860: los binarios son aarch64 y requieren el runtime `/opt/lib`; no funcionan en GPU convencionales ni en otras NPU sin recompilacion.
- El kernel de prefill esta fijado a 256 filas; lotes mayores se reenvian desde el host, lo que puede degradar el throughput en cargas con prompts muy largos.
- Contexto limitado a 9216 celdas por defecto; ampliarlo depende de la asignacion de KV de llama.cpp y de la memoria disponible en la placa.
- La cuantizacion NVFP4 de la torre de lenguaje puede introducir perdida de calidad frente al modelo base en BF16; la model card no publica comparativas de perplexidad frente al original.
- Concurrencia limitada a una peticion simultanea recomendada, lo que restringe el uso como servicio multiusuario.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada; deben evaluarse a partir de la model card de Qwen3-VL-4B-Instruct.
- Idiomas soportados no declarados; los ejemplos de la model card estan en chino e ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; conviene revisar igualmente los terminos del modelo Qwen original.
- El repositorio tiene pocas descargas (33) y cero likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-VL-4B-Instruct-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Codigo de llama.cpp adaptado: https://github.com/ZHEQIUSHUI/llama.cpp
- Axera Semiconductor: https://axera-tech.com/en
- Producto M57 de Axera: https://www.axera-tech.com/en/product/2826.html

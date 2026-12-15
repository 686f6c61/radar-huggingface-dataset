# compactintelligence-ai/Terminus-1-MLX-8bit

## Resumen

Terminus 1 es un modelo de lenguaje multilingue de 1.700 millones de parametros desarrollado por Compact Intelligence. Esta ficha corresponde a la variante MLX de 8 bits, un build cuantizado pensado especificamente para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`. El modelo destaca por cubrir nueve idiomas, con especial enfasis en lenguas indias (hindi, bengali, tamil, telugu, kannada, malayalam, marathi y guyaratí) ademas del ingles, un ambito historicamente poco atendido en modelos de este tamano.

La arquitectura emplea atencion hibrida con ventana deslizante de 512 tokens combinada con atencion completa en un patron de 3 capas deslizantes por cada capa de atencion completa, sobre 28 capas totales y una dimension oculta de 2048. El modelo soporta una longitud de contexto de 32.768 tokens y un vocabulario de 65.536 entradas. Su relevancia actual radica en ofrecer una alternativa compacta y ejecutable en hardware de consumo (Macs de 8 a 16 GB) para aplicaciones multilingues que incluyan idiomas del subcontinente indio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding-window + atencion completa) |
| Parametros totales | 1,7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 8 bits (MLX, modo affine, group size 64, 8,50 bits por peso); existen builds adicionales en 4 bits, BF16 y ONNX |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, kannada, malayalam, marathi y guyaratí |
| Licencia | Compact Open Model License v1.0 |
| Formato de pesos | MLX safetensors (repo de 1,8 GB; pesos de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 28 capas con una dimension oculta de 2048 y un vocabulario de 65.536 tokens. La innovacion arquitectonica principal es la atencion hibrida: por cada bloque de tres capas con atencion de ventana deslizante de 512 tokens se intercala una capa de atencion completa, lo que reduce el coste computacional en contextos largos sin renunciar a la capacidad de atender globalmente a la secuencia. La atencion usa 8 cabezas de consulta y 2 cabezas KV (GQA con ratio 4:1), dimension de cabeza de 256 y una puerta de salida sigmoide.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificacion especulativa. La variante aqui descrita es una cuantizacion de 8 bits del modelo base Terminus 1, con modo affine y group size de 64, que segun el autor pasa la comprobacion de identidad y genera texto coherente, aunque no es bit-identica a los pesos BF16 de referencia.

## Capacidades

- Generacion de texto en nueve idiomas, con enfasis en ingles y ocho lenguas indias.
- Razonamiento y conversacion multi-turno con contexto de hasta 32.768 tokens.
- Atencion eficiente en contextos largos gracias a la ventana deslizante de 512 tokens combinada con capas de atencion completa.
- Capacidad de mantener la identidad del modelo (comprobacion de identidad con decodificacion greedy: "I'm Terminus 1, an AI assistant developed by Compact Intelligence").
- Ejecucion local en Apple Silicon mediante `mlx-lm`, con API de Python y CLI de generacion.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistentes multilingues en el subcontinente indio: el modelo puede gestionar conversaciones en hindi, bengali, tamil, telugu, kannada, malayalam, marathi y guyaratí ademas de ingles, lo que lo hace adecuado para aplicaciones de atencion al cliente o soporte en regiones donde estos idiomas son predominantes.
- Ejecucion local en portatiles Apple Silicon: con 1,7 GB de pesos y un pico de memoria de 1,92 GB en un M2 de 8 GB, permite desplegar un asistente conversacional completamente offline en Macs de gama de entrada.
- Generacion de texto en contextos largos: la ventana de 32.768 tokens permite resumir documentos extensos, analizar contratos o procesar conversaciones largas sin truncar informacion.
- Prototipado rapido de aplicaciones de IA en desarrollo: el formato MLX y la libreria `mlx-lm` simplifican la integracion en scripts de Python y flujos de trabajo de investigacion en macOS.
- Traduccion y transcripcion entre ingles y lenguas indias: el modelo puede emplearse como base para tareas de traduccion automatica o generacion de contenido multilingue en entornos con recursos limitados.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse localmente y no requerir conexion a la nube, es adecuado para aplicaciones en zonas con infraestructura de red limitada.
- Evaluacion comparativa de cuantizaciones: al existir builds en 4 bits, 8 bits y BF16, sirve como caso de estudio para medir el impacto de la cuantizacion en calidad y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor unicamente reporta mediciones de memoria y comprobacion de identidad en un M2 de 8 GB:

| Metrica | Valor |
|---|---|
| Pesos | 1,7 GB |
| Memoria pico | 1,92 GB |
| Bits por peso | 8,50 |
| Group size | 64 |
| Modo | affine |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 1,92 GB de pico en un M2 de 8 GB (medicion del autor); pesos de 1,7 GB.
- GPU recomendadas: Apple Silicon (segun el autor, Macs de 16 GB o mas para esta variante de 8 bits; la variante de 4 bits esta pensada para Macs de 8 GB).
- Cabe en GPU de consumo: si, en Macs con Apple Silicon; las GPU NVIDIA no son el objetivo de este build MLX (para ellas existen los builds GGUF y ONNX).
- Opciones de despliegue: `mlx-lm` (CLI y Python), Ollama, LM Studio; tambien existen builds GGUF y ONNX del modelo base.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. La unica comparativa disponible es entre los distintos builds del propio Terminus 1:

| Build | Tamano | Memoria pico | Uso recomendado |
|---|---:|---:|---|
| 4-bit | 917 MB | 1,06 GB | Macs de 8 GB, el mas rapido |
| 8-bit | 1,7 GB | 1,92 GB | 16 GB o mas, casi sin perdida |
| BF16 | 3,4 GB | 3,5 GB | referencia |

## Limitaciones y advertencias

- Al ser un build cuantizado, no es bit-identico a BF16; las puntuaciones de benchmarks diferiran ligeramente de las del modelo de referencia.
- No se dispone de informacion sobre sesgos conocidos ni sobre riesgos de alucinacion especificos del modelo.
- La longitud de contexto efectiva puede verse afectada por la ventana deslizante de 512 tokens en las capas que la emplean, aunque las capas de atencion completa mitigan esta limitacion.
- La licencia Compact Open Model License v1.0 es una licencia "other" con condiciones especificas; es necesario revisar el texto completo antes de uso comercial.
- El modelo esta orientado a Apple Silicon; para otros entornos hay que usar los builds GGUF u ONNX.
- No se dispone de informacion sobre soporte de tool calling, agentes o capacidades multimodales, por lo que no deben asumirse en produccion.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-8bit
- Modelo base: https://huggingface.co/compactintelligence-ai/Terminus-1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Ollama: https://ollama.com/varundaiyame/terminus-1
- LM Studio: https://lmstudio.ai/hobermallow/terminus-1
- Build GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Build MLX BF16: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Build ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Build MLX 4-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
- Licencia: https://github.com/varun29-git/terminus-1/blob/main/LICENSE

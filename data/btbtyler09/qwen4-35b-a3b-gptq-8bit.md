# btbtyler09/Qwen4-35B-A3B-GPTQ-8bit

## Resumen

Qwen4-35B-A3B-GPTQ-8bit es una cuantizacion GPTQ de 8 bits del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen (Alibaba). Se trata de un transformer de tipo mixture-of-experts (MoE) con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text), disenado para tareas de generacion de texto, razonamiento, codigo y comprension visual. La cuantizacion la ha realizado el usuario btbtyler09 y mantiene en BF16 los componentes mas sensibles: el codificador visual, el modulo MTP (multi-token prediction), las capas de atencion lineal y la tabla de embeddings n-gram.

El modelo base declara 35B de parametros en su denominacion comercial, pero los pesos safetensors del repositorio cuantizado suman 56.823.261.843 parametros totales (incluyendo el codificador visual y los componentes no cuantizados). Al ser un MoE con 3B de parametros activos por token, ofrece un equilibrio entre capacidad y coste de inferencia que lo hace atractivo para despliegues con requisitos de razonamiento y vision.

Su relevancia actual radica en que permite ejecutar un modelo multimodal MoE de gran tamano en configuraciones multi-GPU con memoria moderada gracias a la cuantizacion de 8 bits, con soporte explicito para vLLM (incluido un fork para AMD MI100 gfx908) y con parsers de tool calling y razonamiento integrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y modulo MTP (multi-token prediction), multimodal (vision + texto) |
| Parametros totales | 56.823.261.843 (segun safetensors del repo cuantizado) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 65.536 tokens (configurado en `--max-model-len 65536`) |
| Tipos de cuantizacion | GPTQ 8-bit, group size 32, simetrica; vision encoder, MTP, capas de atencion lineal y tabla n-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B de parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Incorpora capas de atencion lineal (que en esta cuantizacion se mantienen en BF16 por su sensibilidad numerica) y un modulo MTP (multi-token prediction), una tecnica de decodificacion especulativa que permite predecir varios tokens por paso y aumentar el throughput. Tambien incluye un codificador visual para entrada image-text-to-text y una tabla de embeddings n-gram que en el despliegue vLLM se mantiene en memoria host fijada (pinned host memory), aproximadamente 9,5 GiB por GPU.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo con GPTQModel v7.15.0 aplicando GPTQ de 8 bits con group size 32 y simetria, dejando en BF16 los modulos criticos para preservar la calidad en vision, atencion lineal y decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con parser de razonamiento dedicado (`--reasoning-parser qwen4`) que separa los tokens de pensamiento de la respuesta final.
- Comprension de imagen y texto (pipeline image-text-to-text): el codificador visual se mantiene en BF16, por lo que conserva la calidad de representacion visual.
- Tool calling / function calling nativo, con `--enable-auto-tool-choice` y `--tool-call-parser qwen4` en vLLM.
- Soporte de agentes y razonamiento multi-paso gracias al modulo MTP y al parser de razonamiento.
- Generacion de codigo y matematicas (capacidad esperada del modelo base Qwen4; no se detalla en la informacion disponible).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modo thinking con etiquetas think gestionado por el parser de razonamiento de vLLM.
- Decodificacion especulativa mediante MTP, que acelera la generacion manteniendo la calidad.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens e interpretar imagenes enviadas por el usuario (capturas, fotos de productos) junto al texto, lo que permite resolver incidencias que requieren comprension visual.
- Generacion de codigo en produccion: el soporte de tool calling y el parser qwen4 permiten integrarlo en pipelines de CI/CD y asistentes de IDE que invocan herramientas externas (compiladores, linters, APIs) de forma estructurada.
- Agentes autonomos multi-paso: la combinacion de razonamiento con etiquetas think, MTP y function calling lo hace adecuado para orquestar tareas que requieren planificacion y ejecucion de herramientas en varios pasos.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre graficos, tablas e infografias en informes, con contexto largo para documentos extensos.
- Asistencia tecnica especializada: con 3B de parametros activos por token, el coste de inferencia por consulta es contenido, lo que permite desplegarlo en servidores multi-GPU para dar servicio a equipos de soporte tecnico con requisitos de razonamiento profundo.
- Despliegue en infraestructura AMD MI100: el repositorio incluye una imagen Docker de vLLM para ROCm gfx908, lo que permite reutilizar hardware AMD MI100 existente en lugar de migrar a NVIDIA, con tensor-parallel de 4 GPUs.
- Procesamiento por lotes de imagenes y texto: la cuantizacion de 8 bits reduce la huella de pesos y permite servir lotes grandes con `--max-num-batched-tokens 8192`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 84,3 GB en disco; con GPTQ 8-bit y componentes en BF16, el despliegue de referencia usa 4 GPUs con `--gpu-memory-utilization 0.90`. La tabla de embeddings n-gram se mantiene en memoria host fijada (~9,5 GiB por GPU), por lo que se recomienda planificar unos 100 GB de RAM host para un servidor de 4 GPUs.
- GPUs recomendadas: el autor valida el despliegue en 4x AMD MI100 (gfx908) con ROCm; para NVIDIA se puede usar vLLM estandar con tensor-parallel, aunque no se detalla configuracion validada.
- GPU de consumo: no disponible; el modelo completo no cabe en una GPU consumer de 24 GB ni con cuantizacion de 8 bits (los pesos superan los 50 GB).
- Opciones de despliegue: vLLM (fork ROCm gfx908 del autor, imagen `docker.io/btbtyler09/vllm-rocm-gfx908:v0.35.0rc0.dev-qwen4-r6-serve`), transformers con `--trust-remote-code`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Ajustes de rendimiento documentados: `--attention-backend TRITON_ATTN` es obligatorio en MI100 (la eleccion automatica es ~10x mas lenta); `--compilation-config '{"mode":0,"cudagraph_mode":"FULL_DECODE_ONLY"}'` activa grafos de decodificacion sin compilacion con salida identica al modo eager; `--max-num-batched-tokens 8192` para el prefill.
- Latencia y throughput: no disponible (no se publican numeros).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (MoE multimodal de ~35B con 3B activos).

## Limitaciones y advertencias

- La cuantizacion GPTQ de 8 bits puede introducir degradacion numerica frente al modelo base en BF16, especialmente en tareas de razonamiento matematico y codigo; no se han publicado evaluaciones comparativas.
- Los componentes en BF16 (vision, MTP, atencion lineal, tabla n-gram) requieren memoria adicional y hacen que el despliegue dependa de un fork especifico de vLLM para ROCm gfx908; la imagen Docker se describe como "work in progress".
- La tabla de embeddings n-gram en memoria host fijada implica un consumo de RAM host significativo (~100 GB para 4 GPUs) que debe planificarse.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas en la model card.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, lo que impide garantizar calidad multilingue en produccion.
- Restricciones de licencia: Apache 2.0, que permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos del repositorio original Qwen/Qwen4-35B-A3B.
- El repositorio tiene muy pocas descargas (85) y cero likes, y fue creado recientemente; no hay evidencia de validacion por parte de la comunidad.
- Requiere `--trust-remote-code` para cargar el tokenizer y processor de Qwen4, lo que implica ejecutar codigo del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/btbtyler09/Qwen4-35B-A3B-GPTQ-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GPTQModel: https://github.com/modelcloud/gptqmodel
- Perfil del autor de la cuantizacion: https://huggingface.co/btbtyler09

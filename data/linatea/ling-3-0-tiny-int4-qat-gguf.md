# LinaTea/Ling-3.0-Tiny-INT4-QAT-GGUF

## Resumen

Ling-3.0-Tiny-INT4-QAT-GGUF es una conversion sin perdida a formato GGUF del modelo LinaTea/Ling-3.0-Tiny-INT4-QAT, a su vez derivado del modelo base inclusionAI/Ling-3.0-tiny. Se distribuye como un unico archivo `Ling-3.0-Tiny-INT4-QAT-Q4_0.gguf` con cuantizacion Q4_0 (W4A16) y cuantizacion Q4_0 tambien en las claves y valores de atencion MLA. El objetivo es ofrecer un artefacto directamente cargable en `llama.cpp` y en cualquier runtime compatible con la arquitectura `bailingmoe3`, sin necesidad de cambios en el loader ni en los metadatos.

El modelo base es un MoE con 7.893.392.800 parametros totales (segun los metadatos del Hub) y arquitectura `bailingmoe3`, que combina expertos mezclados con mecanismos de atencion MLA y estado recurrente KDA. El repositorio ocupa 5,2 GB e incluye el GGUF, informes de verificacion, checksums, especificaciones de conversion y un log de prueba de `llama-cli`. La licencia es MIT, heredada del modelo base.

La relevancia de esta ficha radica en que la conversion preserva bit a bit los valores dequantizados del artefacto QAT de origen: los 303 tensores Q4_0 tienen una diferencia absoluta maxima de 0,0 frente al modelo original, segun el informe `q4_0_lossless_report.json`. Esto permite ejecutar en CPU o GPU de consumo un modelo QAT sin perder calidad por una re-cuantizacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE con atencion MLA y estado recurrente KDA) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (W4A16, grupo 32), Q4_0 KV para atencion MLA; tensor `attn_k_b.weight` en F16; 215 tensores en F32; `token_embd.weight` y `output.weight` en F16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico `Ling-3.0-Tiny-INT4-QAT-Q4_0.gguf`, `general.file_type=2`, `general.quantization_version=2`) |

## Arquitectura y entrenamiento

El modelo base `inclusionAI/Ling-3.0-tiny` utiliza la arquitectura `bailingmoe3`, exportada por el convertidor oficial `conversion/bailingmoe3.py` de `llama.cpp`. La arquitectura combina capas de expertos mezclados (MoE) con atencion MLA (Multi-head Latent Attention) y un mecanismo recurrente KDA. El archivo GGUF contiene 526 tensores: 303 tensores Q4_0 que cubren todas las proyecciones lineales W4A16 (atencion, proyecciones KDA, proyecciones MLA, expertos densos, compartidos y enrutados), 6 tensores `attn_k_b.weight` en F16 que preservan el eje de cuantizacion original tras la transposicion que realiza el convertidor oficial, y 215 tensores F32 que incluyen normas, routers (`ffn_gate_inp.weight`), `exp_probs_b.bias`, `ssm_a`, `ssm_dt.bias` y `ssm_conv1d_*`. Los tensores `token_embd.weight` y `output.weight` permanecen en F16.

El artefacto de origen es un modelo QAT W4A16 con 9.066 tensores lineales en INT4 con signo (rango [-8, 7]), grupo de tamano 32 a lo largo de K y escala FP16 por grupo, mas QAT Q4_0 KV aplicado a las atenciones eager de MLA. El proceso QAT consistio en 32 pasos de entrenamiento con Adafactor, tasa de aprendizaje `1e-5`, longitud de secuencia 128 y una unica GPU RTX 6000D, sobre un pequeno conjunto de calibracion compuesto por codigo Python. Segun la propia model card, se trata de un artefacto QAT de tipo smoke o especifico de dominio, no de una ejecucion amplia de recuperacion de rendimiento con benchmarks. La conversion a GGUF es sin perdida: el INT4 con signo se mapea a nibble sin signo con `q_u = q + 8`, la escala FP16 de grupo 32 se copia bit a bit como `d` del bloque Q4_0 y el empaquetado adyacente se reempaqueta al diseno de medio bloque de GGML.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo y matematicas: no se detalla en la model card, pero el QAT de origen se calibro con codigo Python.
- Soporte multi-turno mediante plantilla de chat incluida en los metadatos del GGUF.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Arquitectura MoE con enrutado de expertos, atencion MLA y estado recurrente KDA.
- Ejecutable en cualquier runtime que soporte la arquitectura `bailingmoe3` (llama.cpp, `llama-server` y, con la version adecuada, vLLM con soporte GGUF).
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia en CPU o host sin GPU dedicada: el archivo GGUF Q4_0 de 5,2 GB se carga directamente en `llama-cli` o `llama-server`; en el host A2 910B3 de pruebas genero 18,6 t/s con evaluacion de prompt a 70,1 t/s en CPU con 8 hilos.
- Despliegue en GPU de consumo: al ocupar 5,2 GB en disco y una huella de VRAM cercana al tamano del archivo, cabe en tarjetas de gama media con 8 GB o mas.
- Servidor de chat local: `llama-server -m Ling-3.0-Tiny-INT4-QAT-Q4_0.gguf --host 0.0.0.0 --port 8080` expone un endpoint compatible con la API de OpenAI para prototipos conversacionales en ingles y chino.
- Generacion de codigo en entornos con recursos limitados: el modelo se calibro con codigo Python y, al estar en INT4 QAT con verificacion sin perdida frente al artefacto de origen, mantiene los valores dequantizados exactos del modelo QAT.
- Evaluacion de cuantizacion QAT en produccion: el repositorio incluye `q4_0_lossless_report.json` y `build_specs.json` para auditar la correspondencia tensor a tensor y verificar la reproducibilidad de la conversion.
- Integracion en pipelines de CI o entornos air-gapped: un unico archivo GGUF con checksum SHA256 permite distribuir el modelo de forma autocontenida sin dependencias de tokens de acceso al Hub.
- Experimentacion con arquitecturas MoE hibridas: util para estudiar el comportamiento de `bailingmoe3` con atencion MLA y estado KDA en un modelo de 7,9 mil millones de parametros totales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento reportados son de la prueba de humo en `llama-cli` sobre CPU en un host A2 910B3 con build `b1-15dd768`, prompt "The capital of France is", temperatura 0, 8 hilos y contexto 128:

| Metrica | Valor |
|---|---|
| Evaluacion de prompt | 70,1 t/s |
| Generacion | 18,6 t/s |
| `ftype` reportado | Q4_0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GB para los pesos Q4_0, mas overhead de contexto KV y buffers de ejecucion; se recomienda un minimo de 6 GB para contexte corto y 8 GB o mas para contextos medios.
- GPU recomendadas: cualquier GPU con 8 GB de VRAM o mas; en el entorno de pruebas se uso un acelerador A2 910B3, pero la prueba documentada fue en CPU.
- Cabe en GPU de consumo con 8 GB (por ejemplo, gama media y alta de una y dos generaciones recientes); no hay datos especificos por modelo de GPU.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), cualquier runtime GGUF compatible con `bailingmoe3`; vLLM con soporte GGUF si la version instalada incluye `bailingmoe3`.
- Latencia y throughput: 70,1 t/s de evaluacion de prompt y 18,6 t/s de generacion en CPU con 8 hilos y contexto 128. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LinaTea/Ling-3.0-Tiny-INT4-QAT-GGUF | 7,89 mil millones (total) | no disponible | Q4_0 GGUF, Q4_0 KV, W4A16 | MIT | Hugging Face, single-file GGUF |
| LinaTea/Ling-3.0-Tiny-INT4-QAT | 7,89 mil millones (total) | no disponible | INT4 + FP16 (formato empaquetado) | MIT | Hugging Face, safetensors no confirmado |
| inclusionAI/Ling-3.0-tiny | 7,89 mil millones (total) | no disponible | pesos completos | MIT | Hugging Face |

Los tres modelos comparten parametros y licencia; las diferencias se limitan al formato de cuantizacion y al formato de pesos. No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoria con los que contrastar rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- El QAT de origen es un artefacto de humo o especifico de dominio, calibrado con 32 pasos sobre un conjunto pequeno de codigo Python; no hay evidencia de que el rendimiento se mantenga en tareas generales fuera de ese dominio.
- No se han publicado evaluaciones de calidad (perplejidad, MMLU, HumanEval, etc.) ni del modelo base ni de las versiones cuantizadas.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- No se documenta la longitud de contexto soportada, lo que impide planificar aplicaciones con ventanas largas sin hacer pruebas previas.
- Riesgo de alucinacion no cuantificado: al ser un modelo de 7,89 mil millones de parametros totales y sin benchmarks publicados, hay que validar las salidas en cada caso de uso.
- La arquitectura `bailingmoe3` requiere un runtime actualizado; versiones antiguas de vLLM o de otros backends GGUF no pueden cargar el archivo.
- Los 6 tensores `attn_k_b.weight` en F16 implican un pequeno aumento de VRAM y un tratamiento distinto en el loader respecto al resto de la atencion.
- El repositorio tiene 0 descargas y 0 likes en el Hub en el momento de redactar la ficha, y fue creado el 2026-12-24, por lo que no ha sido ampliamente validado por la comunidad.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion siempre que se mantenga el aviso de copyright; aun asi, conviene confirmar los terminos del modelo base `inclusionAI/Ling-3.0-tiny`.
- La prueba de ejecucion se realizo en CPU; no hay datos de latencia ni de memoria en GPU en la informacion disponible.

## Enlaces

- Modelo GGUF: https://huggingface.co/LinaTea/Ling-3.0-Tiny-INT4-QAT-GGUF
- Artefacto INT4 QAT de origen: https://huggingface.co/LinaTea/Ling-3.0-Tiny-INT4-QAT
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- SHA256 del GGUF: 4afdd8e242e3c9b2c32d93e158251355d9d115d47c2b60c54c783a0d706b2d80

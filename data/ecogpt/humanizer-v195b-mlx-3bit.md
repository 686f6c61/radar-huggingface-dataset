# ecogpt/humanizer-v195b-MLX-3bit

## Resumen

EcoHuman-1 (MLX 3-bit) es un ajuste fino (fine-tune) del modelo denso de 122.600 millones de parametros `mistralai/Mistral-Large-Instruct-2411`, especializado en "humanizar" textos: reescribir borradores para que suenen a escritura humana natural conservando voz, registro y punto de vista. Lo desarrolla Karsten Palmer para EcoGPT, la plataforma de chat con IA que planta arboles, y se distribuye como un checkpoint cuantizado en 3 bits para Apple Silicon mediante el framework MLX.

La relevancia practica del modelo es que es la unica build de EcoHuman-1 de 122,6B disenada para caber en un Mac de 64 GB de memoria unificada: pesa 53,65 GB con cuantizacion afin de 3 bits y `group_size=64`, mientras que las versiones 4, 6 y 8 bits exigen equipos de 96 a 192 GB. La ficha del autor reporta resultados en detectores de texto generado como GPTZero 5.0b (89/112 en el master BF16) y en su suite interna EcoSlop-9B.

El modelo es de proposito unico: no es un asistente general, sino una herramienta de reescritura de un solo paso (one-shot), orientada a documentos en ingles (`student_docs_30` y All-112). Su licencia propietaria "mrl" y su dependencia Ecosistema MLX limitan su uso a despliegues locales en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B (dato del autor; no verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita; la guia de despliegue recomienda `--max-kv-size 4096` |
| Tipos de cuantizacion | 3 bits MLX affine (`group_size=64`), ~53 GiB; KV cache cuantizable a 4 u 8 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | "other" (nombre: mrl; enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122.600 millones de parametros, y se ajusta mediante fine-tuning supervisado para la tarea de reescritura humanizadora. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni los hiperparametros del ajuste, por lo que esos datos se consideran no disponibles.

La diferenciación tecnica de este release es la cuantizacion divisionaria: MLX affine de 3 bits con `group_size=64`, que reduce el master BF16 (228,4 GiB) a 53,65 GB y permite la inferencia en Apple Silicon de 64 GB. El repo incluye un `chat_template.jinja` que envuelve automaticamente el borrador con los delimitadores Mistral `[INST] ... [/INST]` y la instruccion certificada de reescritura, evitando plantillas manuales. La model card recomienda `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`, y cita la mejora de memoria de ventana deslizante de MLX PR #5214 (hasta 21,3x de reduccion). Tambien recomienda cuantizar el KV cache (`--kv-bits 4 --quantized-kv-start 0`) para documentos largos.

## Capacidades

- Reescritura humanizadora de borradores: convierte texto generado o plantillas en prosa con voz y registro humano, manteniendo el idioma y el punto de vista.
- Redaccion en ingles de ensayos, memorandos y documentos academicos o estudiantiles (`student_docs_30`, All-112).
- Generacion de texto en un solo paso (one-shot, `K=1`) con una instruccion de reescritura predefinida.
- Despliegue local via CLI de `mlx_lm`, servidor compatible con la API de OpenAI, API de Python y LM Studio.
- Gestion de contexto largo con KV cache cuantizado de 4 bits hasta 4096 tokens.
- Capacidades de tool calling, function calling, agentes, vision, audio o modo razonamiento: no disponibles segun la informacion proporcionada.
- Multilingue: no disponible; solo ingles declarado.

## Casos de uso

- Reescritura de borradores academicos en local: un estudiante o profesor puede pasar un capitulo o apunte por la CLI de `mlx_lm` y obtener una version con tono natural sin enviar el texto a un proveedor en la nube, gracias a que el modelo cabe en 64 GB de memoria unificada.
- Redaccion editorial en el puesto de trabajo: mediante el servidor local con API de OpenAI, integrable en Cursor, Open WebUI u otras interfaces, para reescribir articulos y memorandos en ingles mientras se edita.
- Investigacion sobre deteccion de texto generado: el modelo sirve como generador de referencia para evaluar detectores como GPTZero 5.0b o EcoSlop-9B con los datos certificados del autor (All-112, `student_docs_30`).
- Evaluaciones comparativas de cuantizacion: los tres checkpoints de referencia (BF16, FP8_BLOCK, NVFP4+NFP8) permiten estudiar el impacto de la cuantizacion en tareas de deteccion, con cifras como 89/112 frente a 90/112 en All-112.
- Generacion de voz de marca (writing-voice) en flujos locales: aplicar el modelo como paso de post-procesado de plantillas en un pipeline de contenido para dar uniformidad de registro.
- Experimentacion en entornos sin conexion ni telemetria: al ejecutarse en Apple Silicon con `mlx-lm`, permite prototipar reescritura documental en entornos con restricciones de privacidad o sin acceso a red.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son referencias del propio autor, comparadas entre los checkpoints master y cuantizados de EcoHuman-1 (no hay comparativa con modelos externos):

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (FP8_BLOCK) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (hibrido NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el master BF16 esta certificado con 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM (memoria unificada) estimada: ~53,65 GB de pesos para este checkpoint de 3 bits; la model card recomienda 64 GB de un Mac y ajustar `sudo sysctl iogpu.wired_limit_mb=57344` en macOS de 64 GB (el valor por defecto es de ~48 GB y se reinicia al reiniciar).
- GPU recomendadas: Apple Silicon (M1 a M5) con backend Metal MLX; no es una build para GPUs NVIDIA, A100, H100 o RTX 4090 (requeririan otras builds del mismo modelo o conversion).
- Cabe en GPU de consumo: solo en Apple Silicon de 64 GB o superior; en Mac de 16-32 GB el autor recomienda las variantes `humanizer-mini-9b/14b/27b-MLX-4bit` y en 36-48 GB la `mini-27b-MLX-8bit`.
- Opciones de despliegue: `python -m mlx_lm generate`, `python -m mlx_lm server` (API compatible con OpenAI en el puerto 8080), API de Python (`mlx_lm.load` / `generate`) y LM Studio (backend MLX en macOS). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para este checkpoint; la model card cita 48,8 tok/s en M5 Pro solo como referencia de la variante mini-9b-MLX-4bit, no de este modelo.
- Parametros de decodificacion certificados: `--temp 1.02 --top-p 0.96 --min-p 0.020 --max-tokens 1600`, con `--kv-bits 4 --quantized-kv-start 0 --max-kv-size 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 MLX 3-bit (este) | 122,6B denso | ~4096 recomendado | 89/112 GPTZero 5.0b en el master BF16 (referencia del autor) | mrl (other) | HF, MLX, ~53,65 GB |
| EcoHuman-1 BF16 master | 122,6B denso | no disponible | 89/112 (79,5%) | mrl | HF, 228,4 GiB |
| EcoHuman-1 FP8_BLOCK | 122,6B denso | no disponible | 89/112 (79,5%), RegMech 93,8% | mrl | HF, 115,0 GiB |
| EcoHuman-1 NVFP4+FP8 | 122,6B denso | no disponible | 90/112 (80,4%) | mrl | HF, 79,64 GiB |
| `humanizer-mini-27b-MLX-8bit` | 27B | no disponible | no disponible | no disponible | HF, 28,6 GB (referencia en la ficha) |
| Mistral-Large-Instruct-2411 (base) | 122,6B denso | no disponible | no disponible en la informacion | licencia Mistral | HF (modelo base) |

Para modelos externos de humanizacion (proposito equivalente) la informacion disponible no permite comparativa.

## Limitaciones y advertencias

- Alcance linguistico unico: solo ingles declarado, por lo que no es adecuado para reescritura en castellano u otros idiomas sin evaluacion previa.
- Proposito restringido: es un modelo de reescritura humanizadora one-shot, no un asistente general ni un modelo de codigo o razonamiento; usarlo fuera de su tarea certificada degrada la calidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de reescritura puede introducir cambios no solicitados en el contenido del borrador.
- Licencia "other" (mrl): uso comercial, redistribucion y condiciones de atribucion deben verificarse en el archivo LICENSE antes de produccion; no se puede asumir permisividad.
- Restriccion de hardware: esta build depende de Apple Silicon y MLX; no hay pesos GGUF ni safetensors estandar para GPUs NVIDIA, lo que impede desplegarla en vLLM, TGI o llama.cpp.
- Requisito de version: se necesita `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`; versiones anteriores pierden las optimizaciones de memoria citadas.
- Parametros sin verificar: el recuento de 122,6B y las cifras de benchmarks son datos del autor no verificados de forma independiente; los resultados de deteccion (GPTZero, EcoSlop) provienen de la propia suite del autor y pueden estar sesgados hacia su ecosistema.
- Ajuste de memoria: en Mac de 64 GB, sin `iogpu.wired_limit_mb=57344` y KV cache cuantizado, el modelo puede fallar por falta de memoria en documentos largos.
- Sesgos: no hay informacion sobre sesgos demograficos, de estilo o de contenido en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Ecosistema EcoGPT: https://ecogpt.com/
- EcoGPT (version francesa): https://ecogpt.com/fr
- ecogpt.co (impacto ambiental del uso de IA): https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Perfil del fine-tuner: https://huggingface.co/karsten-ml
- Repo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Variante mini 9B MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Variante mini 14B MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-4bit
- Variante mini 14B MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-14b-MLX-8bit
- Variante mini 27B MLX 4-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-4bit
- Variante mini 27B MLX 8-bit: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Detector dualdet-v3 9B MLX 4-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-4bit
- Detector dualdet-v3 9B MLX 8-bit: https://huggingface.co/ecogpt/dualdet-v3-9b-MLX-8bit
- PR de MLX sobre atencion de ventana deslizante: https://github.com/ml-explore/mlx/pull/5214
- Chat de EcoGPT en ChatGPT: https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt

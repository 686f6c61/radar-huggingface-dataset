# acctxa1/Qwen4-35B-A3B-Uncensored-AD-Q4_K_M-PiTool-AntiSlop-GGUF

## Resumen

Este repositorio contiene una única cuantización GGUF Q4_K_M del modelo Qwen4-35B-A3B en su variante "Uncensored-AD", una versión abliterada (con los mecanismos de rechazo atenuados) producida por AtomicChat. Sobre esa base, el autor acctxa1 ha fusionado directamente en los pesos dos adaptadores LoRA: Pi, orientado a tool calling, y AntiSlop, orientado a reducir la prosa redundante o "slop". El resultado es un artefacto listo para ejecutarse en llama.cpp sin necesidad de cargar adaptadores externos en tiempo de ejecución.

El modelo subyacente es una arquitectura de mezcla de expertos (MoE) con 256 expertos y 8 activos por token, distribuida en 41 bloques, con una longitud de contexto entrenada de 1.048.576 tokens. El archivo GGUF pesa 36,3 GiB y presenta 5,47 bits por peso. Según los metadatos del repositorio, el modelo base en safetensors declara 56.376.690.560 parámetros totales, un dato que conviene contrastar con la nomenclatura "35B-A3B" del nombre.

La relevancia de esta ficha es doble: por un lado documenta un caso de fusión estática de LoRAs sobre una base cuantizada, con verificación tensorial explícita; por otro, advierte de que el artefacto hereda la licencia del modelo upstream y de que las puntuaciones publicadas de los LoRA originales no son reproducibles tras la abliteración. No hay descargas ni valoraciones registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, identificador interno `qwen4exp` (41 bloques, 912 tensores) |
| Parametros totales | 56.376.690.560 (dato declarado en safetensors del repo); nomenclatura comercial "35B-A3B" |
| Parametros activos | 8 expertos de 256 por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 1.048.576 tokens entrenados; en el ejemplo de uso se limita a 32.768 con `-c 32768` |
| Tipos de cuantizacion | Q4_K_M (5,47 BPW); tensores fusionados conservados en F16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (heredada del modelo base upstream, según el autor) |
| Formato de pesos | GGUF (llama.cpp); visión mediante `mmproj-Qwen4-35B-A3B-BF16.gguf` separado (902 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 41 bloques y 256 expertos, de los cuales se activan 8 por token. El nombre interno `qwen4exp` y la presencia de módulos `mlp.shared_expert.*` y capas QSA (`self_attn.*`) sugieren una variante experimental de la familia Qwen4 con atención de tipo QSA, aunque la model card no detalla el mecanismo. El archivo GGUF se generó con llama.cpp en el commit `72a780e6a6b5e64aee96379f67765760003d7948` y usa `file_type 15`.

El proceso de construcción parte de `Qwen4-35B-A3B-Uncensored-AD-Q4_K_M.gguf`, una abliteración de AtomicChat con escala 1,8, que se deja intacta. Sobre ella se fusionan dos LoRA: Pi (`AtomicChat/Qwen4-35B-A3B-Pi-LoRA`, rango 8, alpha 16, aplicado a `q_proj` y `v_proj` de la capa 39) con peso efectivo 2,0, y AntiSlop (`Sypher760/Qwen4-35B-A3B-AntiSlop-LoRA`, rango 16, alpha 32, sobre 160 módulos que incluyen `mlp.shared_expert.*` de todas las capas y `self_attn.*` de 10 capas QSA) con peso efectivo 1,5. La combinación se calcula como `W + 2.0·B_pi@A_pi + 1.5·B_as@A_as`.

La verificación reportada indica que 752 de los 912 tensores permanecen idénticos byte a byte y solo cambian los 160 fusionados, que se mantienen en F16 para no degradar los deltas (el coseno con q8_0 caería a ~0,22 frente a ~0,9956 en F16). El peor coseno de la recomposición independiente es 0,9956 y el peor ruido/delta 0,094, atribuido al redondeo F16. El incremento de tamaño respecto a la base es de 373 MB (+0,97 %). No se documentan datos de preentrenamiento, número de tokens, composición del corpus ni etapas de RLHF o DPO del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno, con la ventana de contexto entrenada de 1.048.576 tokens.
- Tool calling y function calling, reforzado por la fusión del LoRA Pi.
- Estilo de prosa "des-sloppeado" gracias al LoRA AntiSlop, orientado a reducir redundancia y muletillas.
- Capacidad de visión si se empareja con el `mmproj-Qwen4-35B-A3B-BF16.gguf` (proyector multimodal separado).
- Comportamiento "uncensored": la abliteración reduce los rechazos del modelo base, aunque no los elimina por completo.
- Razonamiento multi-paso y uso como agente, derivado de la base Qwen4-35B-A3B (no verificado de forma independiente en esta ficha).
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de código en local: el modelo puede integrarse en un servidor llama.cpp (`llama-server`) y exponerse mediante una API compatible con endpoints, aprovechando el tool calling fusionado para invocar funciones de edición de archivos o ejecución de tests.
- Automatización de agentes con herramientas: al llevar Pi en los pesos, no requiere cargar adaptadores ni configurar `--lora`, lo que simplifica el despliegue en pipelines de agentes que encadenan llamadas a funciones.
- Generación de documentación técnica: el LoRA AntiSlop está pensado para producir texto menos redundante, adecuado para resúmenes, changelogs y notas de versión.
- Procesamiento de documentos largos: la ventana de 1.048.576 tokens permite analizar repositorios completos o contratos extensos en una sola pasada, siempre que la VRAM lo permita.
- Análisis de imágenes con el proyector mmproj: tareas de descripción, extracción de datos de capturas o diagramas, emparejando el GGUF con el archivo multimodal.
- Experimentación en investigación sobre abliteración y fusión de LoRA: el repositorio documenta la verificación tensorial y sirve como caso de estudio reproducible para estudiar el efecto de fusionar adaptadores sobre una base cuantizada.
- Chat conversacional sin filtros en entornos controlados: útil para pruebas de robustez o generación de contenido creativo, con las advertencias legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 36,3 GiB; se necesita al menos esa cantidad más overhead de contexto KV. Con `-c 32768` y `-ngl 99` conviene reservar del orden de 40-48 GiB, aunque la cifra exacta depende del backend y del tamaño de lote.
- GPU recomendadas: A100 80 GB, H100 80 GB, RTX 6000 Ada (48 GB) o dos RTX 4090 (24 GB cada una) en configuración multi-GPU. Una única RTX 4090 de 24 GB no es suficiente para cargar todos los pesos en VRAM.
- Cabe en GPU de consumo: solo en configuraciones con 48 GB o más (RTX 6000 Ada, RTX 5090 de 32 GB no alcanza para carga completa; requeriría offload parcial a CPU).
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (importando el GGUF), y servidores compatibles con endpoints que acepten GGUF. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput: no disponibles. El uso de 8 expertos activos de 256 reduce el cómputo por token frente a un modelo denso del mismo tamaño total, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| acctxa1/Qwen4-35B-A3B-Uncensored-AD-Q4_K_M-PiTool-AntiSlop-GGUF | 56,4 B totales (MoE, 8/256 activos) | 1.048.576 | no disponible (heredada) | GGUF Q4_K_M | LoRA Pi y AntiSlop fusionados, abliterado |
| AtomicChat/Qwen4-35B-A3B-Uncensored-AD | no disponible en la información | no disponible | no disponible | safetensors / GGUF | Base abliterada sin LoRA fusionados |
| Qwen/Qwen4-35B-A3B | no disponible en la información | no disponible | no disponible | safetensors | Modelo original sin abliterar ni adaptadores |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La fuerza de los LoRA fusionados es fija (Pi 2,0 y AntiSlop 1,5 efectivos); no hay ajuste en tiempo de ejecución una vez fusionados, y cambiarla exige volver a fusionar.
- Ambos LoRA se entrenaron sobre `Qwen/Qwen4-35B-A3B` sin editar, pero este archivo incorpora la abliteración de AtomicChat por debajo; el comportamiento de tool calling y de estilo se transfiere, pero las puntuaciones publicadas de los LoRA no se reproducen exactamente.
- La licencia no está declarada en el repositorio y se hereda del modelo base upstream; es obligatorio verificarla antes de redistribuir o de uso comercial.
- La abliteración reduce los rechazos pero no garantiza la ausencia de contenido sensible; el uso en producción requiere moderación externa y revisión legal.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad ni de tasa de error.
- El contexto entrenado de 1.048.576 tokens no implica que el modelo mantenga calidad a esa longitud; el ejemplo de uso limita a 32.768 tokens.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo base o de la abliteración.
- El repositorio no registra descargas ni valoraciones, por lo que no existe evidencia comunitaria de su funcionamiento en producción.
- La fusión se realizó con un commit concreto de llama.cpp; otras versiones pueden interpretar los metadatos de forma distinta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/acctxa1/Qwen4-35B-A3B-Uncensored-AD-Q4_K_M-PiTool-AntiSlop-GGUF
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-AD
- LoRA Pi: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA
- LoRA AntiSlop: https://huggingface.co/Sypher760/Qwen4-35B-A3B-AntiSlop-LoRA
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B

# detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-UD-Q4_K_M-GGUF

## Resumen

Qwen4-35B-A3B-Pi-Hermes-Concise (UD-Q4_K_M-GGUF) es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen con el LoRA Pi-Hermes-Concise de dymoo ya fusionado en los pesos. El resultado es un modelo de texto orientado a agentes, uso de herramientas y programacion, distribuido en formato llama.cpp y listo para ejecutarse sin cargar adaptadores externos. El repositorio lo mantiene detectivevoke y se apoya en las cuantizaciones de Unsloth y en el modelo base de Qwen.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos, e incluye una tabla de n-gramas por capa ("engram table") almacenada en un archivo separado. Esta ficha se centra en la variante UD-Q4_K_M, aunque el repositorio incluye varias precisiones (de Q1 a Q6) y dos versiones del LoRA: v3 (fusionado a escala 0.75) y v1 (escala 1.0, con ahorro de tokens de razonamiento).

La relevancia actual radica en que permite ejecutar un MoE de 35B en GPU de consumo (por ejemplo, dos RTX 5060 Ti de 16 GB) manteniendo la tabla engram en RAM del sistema, con velocidades de 47-65 tok/s en Q4 y sin necesidad de cargar el LoRA por separado, lo que evita problemas de compatibilidad con tensor parallelism en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con tabla de n-gramas por capa (engram) |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible (se menciona prueba de contexto largo de 128K en benchmarks) |
| Tipos de cuantizacion | GGUF: UD-IQ1_M, UD-Q2_K_XL, UD-Q3_K_XL, UD-Q4_K_M, UD-Q6_K; tabla engram en IQ4_NL, Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token. Una caracteristica destacable es su tabla de n-gramas por capa (engram), un componente grande almacenado en un archivo independiente que puede mantenerse en RAM del sistema mientras los pesos del transformer residen en VRAM. El LoRA Pi-Hermes-Concise de dymoo se entrena para agentes, uso de herramientas y programacion, y en este repositorio se fusiona directamente en los pesos (pre-merged) para evitar la carga de adaptadores en llama.cpp.

El repositorio ofrece dos versiones del LoRA: v3 (10 de diciembre de 2026, fusionado a escala 0.75) y v1 (primera version, fusionado a escala 1.0). La v1 fue disenada para reducir tokens de razonamiento generados, mientras que la v3 deja el razonamiento intacto. En ambos casos se modifican 220 tensores. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Programacion: generacion de codigo con evaluacion en HumanEval.
- Matematicas: resolucion de problemas con evaluacion en GSM8K y MATH-500.
- Uso de herramientas (tool calling / function calling) evaluado con BFCL v3.
- Soporte para agentes: el LoRA esta ajustado especificamente para flujos de agente y uso de herramientas.
- Seguimiento de instrucciones evaluado con IFEval.
- Contexto largo: se reporta una prueba de 128K con 100% de acierto en v3 a 0.75.
- Modo de razonamiento configurable mediante `reasoning_effort` (se menciona `high` en los benchmarks).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (se reporta soporte de 128K) y seguir instrucciones con alta fidelidad (IFEval 84.0% / 88.66% en v3 a 0.75), lo que permite mantener politicas de empresa en respuestas.
- Generacion de codigo en produccion: con HumanEval en torno al 94% y soporte de tool calling (BFCL v3 89.33%), puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias.
- Agentes autonomos con uso de herramientas: el LoRA esta entrenado para agentes y function calling, adecuado para orquestar APIs, consultas a bases de datos o tareas multi-paso.
- Asistentes de razonamiento matematico: con MATH-500 en 92.80% y GSM8K en 96.8% (v1), sirve para tutoria o resolucion de problemas paso a paso.
- Despliegue en hardware de consumo: al caber en dos GPU de 16 GB con la tabla engram en RAM, es viable para prototipos locales, laboratorios o entornos sin acceso a A100/H100.
- Evaluacion de modelos y experimentacion: el repositorio incluye harnesses de evaluacion (`eval/humaneval_bench.py`, `eval/gsm8k_bench.py`) que permiten reproducir benchmarks y comparar versiones del LoRA.
- Generacion de texto con control de verbosidad: la version v1 reduce un 44% los tokens generados en HumanEval y un 21% en GSM8K, util en entornos con coste por token o latencia critica.

## Benchmarks y rendimiento

Resultados publicados por dymoo para v3 (medidos con el LoRA aplicado sobre una cuantizacion SG-IQ4_XS distinta a la de este repositorio; la columna relevante es v3 a 0.75):

| Benchmark | Base | v3 a 1.0 | v3 a 0.75 |
|---|---:|---:|---:|
| IFEval, prompt / instruction (150) | 78.0% / 84.03% | 82.0% / 85.71% | 84.0% / 88.66% |
| HumanEval (164) | 94.51% | 95.12% | 93.90% |
| BFCL v3, tool calling (150) | 90.67% | 89.33% | 89.33% |
| MATH-500 (125) | 94.40% | 94.40% | 92.80% |
| GPQA-Diamond (100) | 65.00% | 63.00% | 64.00% |
| MMLU-Pro (140) | 78.57% | 80.71% | 76.43% |
| HaluEval accuracy (120) | 81.7% | 80.0% | 82.5% |
| Media de los siete | 84.12% | 84.04% | 83.95% |
| Contexto largo 128K | 100.0% | 83.3% | 100.0% |

Resultados propios del autor para v1 (solo los dos archivos Q4 de nivel superior):

| Benchmark | Base | v1 | Cambio |
|---|---:|---:|---:|
| HumanEval pass@1 (164) | 157 (95.7%) | 155 (94.5%) | −1.2 pts |
| HumanEval tokens generados | 115,846 | 64,535 | −44% |
| HumanEval tiempo | 1,034 s | 605 s | −41% |
| GSM8K accuracy (primeros 250) | 248 (99.2%) | 242 (96.8%) | −2.4 pts |
| GSM8K tokens generados | 71,589 | 56,455 | −21% |
| GSM8K tiempo | 684 s | 565 s | −17% |
| Velocidad de decodificacion | 122 tok/s | 122 tok/s | igual |

Nota: la prueba rapida (4/4) incluida en la model card no es un benchmark, solo una comprobacion de funcionamiento.

## Requisitos de hardware

- VRAM estimada para inferencia (Q4): el modelo ocupa 23.7 GB y la tabla engram 11.5 GB (IQ4_NL). La tabla puede residir en RAM del sistema, por lo que la VRAM necesaria es de aproximadamente 23.7 GB mas margen para contexto.
- GPU recomendadas: el autor probo con dos RTX 5060 Ti de 16 GB (32 GB totales) con la tabla engram en RAM. Para Q4 en una sola GPU se necesitaria al menos 24 GB (RTX 4090, RTX 3090, A6000). Para Q1 (10.8 GB) o Q2 (16.2 GB) cabria en GPU de 16 GB o 24 GB.
- Cabe en GPU de consumo: si, con configuraciones multi-GPU o cuantizaciones bajas (Q1/Q2). Q4 requiere 24 GB o repartir entre dos GPU.
- Opciones de despliegue: llama.cpp (`llama-server`) con `-ngl 999 -fa on --jinja -ot per_layer_token_embd=CPU`; el formato GGUF es compatible con Ollama y otros runners de llama.cpp. No se menciona soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: 47-65 tok/s en Q4 con dos RTX 5060 Ti 16 GB y la tabla en RAM (medido por el autor en condiciones de carga concurrente); Q6 alcanza 77-81 tok/s; Q1 58-90 tok/s; Q2 60-70 tok/s; Q3 28-65 tok/s. En v1 se reporta 122 tok/s de decodificacion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo compara las versiones v1 y v3 del mismo LoRA y el modelo base, no con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: HaluEval accuracy de 82.5% en v3 a 0.75, lo que implica que aproximadamente un 17.5% de las respuestas evaluadas pueden contener informacion no fiable.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el contexto maximo no esta declarado explicitamente, aunque se menciona una prueba de 128K.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion. El modelo base Qwen4-35B-A3B y el LoRA de dymoo deben verificarse individualmente, aunque la model card declara Apache 2.0.
- Caveats para produccion: los benchmarks de v3 fueron medidos sobre una cuantizacion distinta (SG-IQ4_XS), no sobre los archivos de este repositorio; el autor indica que no ha evaluado los archivos v3 de este repo. La prueba rapida 4/4 no es un benchmark. La version v1 reduce precision en GSM8K (−2.4 pts) y HumanEval (−1.2 pts) a cambio de menor verbosidad. La tabla engram debe gestionarse aparte (en RAM o con `--ple`), y su precision afecta al error frente a BF16 (IQ4_NL: 0.0758; Q8_0: 0.0053). El tamano del repo es de 230.4 GB, lo que implica descargas grandes si se quieren todas las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/detectivevoke/Qwen4-35B-A3B-Pi-Hermes-Concise-UD-Q4_K_M-GGUF
- LoRA de dymoo: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k

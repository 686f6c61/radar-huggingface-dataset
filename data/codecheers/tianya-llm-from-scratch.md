# codecheers/tianya-llm-from-scratch

## Resumen

Tianya-LLM From Scratch es un modelo de lenguaje GPT entrenado al 100 % desde cero por el autor codecheers (canal Code Cheers!), sin reutilizar pesos preentrenados de terceros. Se trata de un transformer decoder-only de 100.685.568 parametros (con weight tying entre embedding y cabeza de salida) orientado a generacion de texto en chino, con 14 capas, dimension de embedding 768, 12 cabezas de atencion y 4 cabezas KV (GQA), SwiGLU, RMSNorm y RoPE. La longitud de contexto es de 1024 tokens y el vocabulario de 16.384 tokens mediante un tokenizador BPE con separacion de digitos.

El proyecto tiene una finalidad educativa y de investigacion: sirve como referencia reproducible de un pipeline completo de preentrenamiento y SFT en PyTorch, acompanado de codigo en GitHub, scripts de ejecucion y videos explicativos. Se publican dos checkpoints: `anneal_best.pt` (base preentrenada) y `sft_best.pt` (version conversacional tras SFT). El repositorio ocupa 0,8 GB e incluye el tokenizador y sumas de verificacion SHA-256.

Es relevante como ejemplo abierto (licencia MIT) de entrenamiento desde cero con tecnicas modernas de arquitectura (GQA, SwiGLU, RMSNorm, RoPE) en un presupuesto de computo reducido, asi como por su enfoque en mitigar el bucle de repeticion mediante una decodificacion especifica (`generate_v3.py`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT) con GQA, SwiGLU, RMSNorm y RoPE (theta=10000) |
| Parametros totales | 100.685.568 (weight tying) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`, sin versiones GGUF publicadas) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`sft_best.pt`, `anneal_best.pt`); tokenizador JSON BPE de 16.384 tokens |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con 14 capas, `n_embd=768`, 12 cabezas de consulta y 4 cabezas clave-valor (GQA con ratio 3:1), capa SwiGLU de dimension intermedia 2048, normalizacion RMSNorm y codificacion posicional rotatoria RoPE con theta=10000. El vocabulario es de 16.384 tokens generado con un BPE que separa digitos individualmente, lo que facilita el manejo de numeros aunque el modelo no tenga capacidad aritmetica fiable. Los embeddings de entrada y la proyeccion de salida comparten pesos, lo que explica que el conteo total de parametros sea de 100.685.568.

El entrenamiento se realizo integramente desde cero, sin inicializacion con pesos externos. El corpus neto de entrenamiento ronda los 49,04 millones de tokens (aproximadamente 0,49 tokens por parametro), una relacion muy baja respecto a los estandares de modelos de produccion, lo que situa al modelo en regimen de undertraining deliberado propio de un ejercicio educativo. Se publican dos checkpoints: uno base tras preentrenamiento (`anneal_best.pt`) y otro tras SFT (`sft_best.pt`) para uso conversacional. No se detalla en la informacion disponible la composicion exacta del dataset, el uso de RLHF/DPO ni hiperparametros de entrenamiento.

## Capacidades

- Generacion de texto en chino en formato de dialogo (checkpoint `sft_best.pt`) y continuacion de texto (checkpoint base).
- Razonamiento conversacional de corto alcance dentro de la ventana de 1024 tokens.
- Manejo de numeros a nivel de token gracias al BPE con separacion de digitos, aunque sin capacidad aritmetica fiable.
- Mecanismo de rechazo honesto ante preguntas fuera de dominio en una parte de los casos evaluados (4/5 en pruebas de rechazo).
- Decodificacion anti-repeticion integrada en el script `generate_v3.py` (`rep_penalty=1.18` y bloqueo de 3/4-gramas).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Docencia y formacion en IA: el modelo y su codigo sirven como ejemplo completo y reproducible de un pipeline from-scratch (tokenizador BPE, preentrenamiento, SFT y decodificacion), adecuado para cursos y talleres donde el objetivo es entender cada etapa.
- Experimentacion academica con arquitecturas modernas: permite estudiar el efecto de GQA, SwiGLU, RMSNorm y RoPE en un modelo de ~100 M de parametros entrenable en hardware modesto.
- Generacion de texto creativo en chino: continuacion de relatos o conversaciones informales en un dominio acotado, aprovechando el checkpoint base `anneal_best.pt` para experimentar con distintos datos de SFT.
- Base para fine-tuning propio: el checkpoint preentrenado `anneal_best.pt` esta pensado para que terceros apliquen su propio SFT sobre dominios especificos (por ejemplo, foros o soporte basico) sin partir de cero.
- Evaluacion de tecnicas de decodificacion: el script `generate_v3.py` y las metricas de repeticion (17 a 0/120 en el conjunto dev) permiten comparar estrategias de penalizacion y bloqueo de n-gramas.
- Demostraciones educativas en video o presentaciones: el modelo se acompana de material audiovisual en Bilibili y YouTube del canal Code Cheers!, util como ejemplo visible de entrenamiento desde cero.
- Pruebas de robustez y rechazo: los conjuntos dev (120 preguntas) y test sellado (100 preguntas) con metricas de respuestas vacias, numeros anormalmente largos y bucles de repeticion sirven como banco de pruebas para evaluar fiabilidad basica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente metricas internas de calidad de generacion con el script `generate_v3.py`:

| Metrica | Dev (120 preguntas) | Test sellado (100 preguntas) |
|---|---|---|
| Respuestas vacias | 0/120 | 0/100 |
| Numeros anormalmente largos | 0/120 | 0/100 |
| Bucles de repeticion triple | 17 -> 0/120 | 0/100 |
| Rechazo honesto fuera de dominio | 4/5 | 4/5 (3/5 por script + 1 revision manual) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en precision completa (FP32, ~384 MiB de checkpoint) y del orden de 0,2-0,3 GB en FP16/BF16, sin contar el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo cabe con holgura en RTX 3060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para 100 M de parametros.
- Cabe en GPU consumer y tambien en CPU: al tratarse de un modelo de ~100 M de parametros y contexto de 1024 tokens, la inferencia en CPU es viable con latencias de decenas de milisegundos por token.
- Opciones de despliegue: el flujo oficial es PyTorch con los scripts del repositorio de GitHub (`chat.py`, `generate_v3.py`). No se publican pesos en GGUF, por lo que llama.cpp, Ollama o LM Studio no son compatibles directamente sin conversion previa. vLLM y TGI no estan soportados de forma nativa para este formato de checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tianya-LLM From Scratch | 100,7 M | 1024 | zh | MIT | Pesos `.pt` en Hugging Face y codigo en GitHub |
| GPT-2 small (referencia) | 124 M | 1024 | en (principalmente) | MIT (pesos OpenAI) | Pesos en safetensors, amplio soporte en llama.cpp/vLLM |
| Qwen2.5-0.5B | ~494 M | 32.768 | multilingue | Apache 2.0 | Pesos safetensors y GGUF, soporte amplio en runtimes |
| SmolLM2-135M | 135 M | 8192 | en (principalmente) | Apache 2.0 | Pesos safetensors y GGUF, soporte amplio en runtimes |

La comparativa se limita a modelos de escala similar; no se dispone de datos de benchmarks publicados de Tianya-LLM que permitan una comparacion cuantitativa directa. Frente a GPT-2 small o SmolLM2-135M, Tianya-LLM emplea arquitectura mas moderna (GQA, SwiGLU, RMSNorm, RoPE) pero con un presupuesto de entrenamiento mucho menor (~49 M de tokens) y soporte exclusivo de chino.

## Limitaciones y advertencias

- Entrenamiento muy limitado: ~49,04 millones de tokens netos (0,49 tokens por parametro), muy por debajo de lo habitual; el modelo esta claramente subentrenado y su conocimiento del mundo es minimo.
- No es fiable en aritmetica de varios pasos, razonamiento condicional complejo ni datos enciclopedicos precisos, segun reconoce el propio autor.
- No tiene acceso a internet ni capacidad de verificacion factual; puede alucinar.
- Riesgo de bucles de repeticion: el autor documenta 17 casos de repeticion triple en 120 preguntas sin el script anti-repeticion; se requiere `generate_v3.py` o una estrategia equivalente para uso practico.
- Ventana de contexto corta (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Soporte exclusivo de chino; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Uso restringido por el propio autor a fines de aprendizaje, investigacion y demostracion tecnica; no debe emplearse en decisiones de inversion, medicas o legales.
- Licencia MIT en pesos y documentacion, lo que permite uso comercial desde el punto de vista legal, pero las limitaciones tecnicas hacen desaconsejable su uso en produccion.
- No se publican pesos en formatos estandar de inferencia optimizada (GGUF, safetensors), lo que anade friccion para integrarlo en herramientas habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codecheers/tianya-llm-from-scratch
- Repositorio de codigo en GitHub: https://github.com/code-cheers/tianya-llm-from-scratch
- Canal de video Code Cheers! (Bilibili / YouTube): referenciado en la model card como origen del material audiovisual "Tianya Shen Tie entrenado como modelo grande - version mejorada"; URL concreta no disponible en la informacion proporcionada.

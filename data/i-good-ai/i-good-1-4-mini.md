# i-good-ai/I.Good-1.4-mini

## Resumen

I.Good-1.4-mini es un modelo de lenguaje de muy pequeno tamano (SLM, *small language model*) en ruso, desarrollado por el usuario i-good-ai y publicado en Hugging Face con licencia Apache 2.0. Se trata de un transformer decoder-only de 34,62 millones de parametros, entrenado desde cero y posteriormente "expandido" a partir de una version anterior denominada I.Good-1.3-max. El modelo se presenta explicitamente como experimental y conversacional, no como un asistente listo para produccion.

El modelo resuelve un nicho muy concreto: mantener dialogos cortos en ruso con un tono desenfadado, respondiendo a provocaciones con provocacion y adoptando un registro coloquial. Su interes principal es academico y de experimentacion: demuestra que es posible entrenar un modelo conversacional funcional con un presupuesto minimo de computo (120,6 millones de tokens de entrenamiento) y desplegarlo en hardware muy modesto.

Con 16 capas, dimension oculta de 384 y 6 cabezas de atencion, el modelo encaja en la categoria de modelos "tiny" y su contexto maximo es de 1024 tokens. No ha pasado por SFT ni por procesos de alineamiento, lo que condiciona fuertemente sus capacidades y limita su uso a entornos de prueba, investigacion o demostraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (16 capas, hidden 384, 6 cabezas de atencion) |
| Parametros totales | 34.615.680 (34,62M); el repo safetensors declara 40.907.136 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (existe version GGUF en el repo) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico con 16 capas, dimension oculta de 384, 6 cabezas de atencion y un tokenizador BPE con vocabulario de 16.000 tokens. El modelo se entreno desde cero y despues se "extendio" a partir de I.Good-1.3-max, aunque la model card no detalla el mecanismo exacto de esa extension (posiblemente inicializacion de pesos o continuacion del preentrenamiento).

El entrenamiento utilizo 120,6 millones de tokens compuestos por dialogos y datos de Wikipedia. El mejor checkpoint se alcanzo en el paso 14.750 con una perdida de validacion de 3,9494, y el entrenamiento finalizo en el paso 15.796. No se menciona el uso de RLHF, DPO ni SFT; de hecho, la model card indica explicitamente que el modelo no ha pasado por SFT ni por alineamiento, lo que explica su comportamiento erratico y su falta de coherencia en respuestas largas.

## Capacidades

- Generacion de texto conversacional corto en ruso.
- Mantenimiento de dialogos multi-turno muy breves (limitado por el contexto de 1024 tokens).
- Respuesta con tono adaptativo: responde con descaro a provocaciones y con disculpas a disculpas.
- Formulacion de preguntas de vuelta y evasion de respuestas directas.
- Generacion de frases sorprendentes, ocasionalmente adecuadas al contexto.
- Ejecucion en hardware muy limitado gracias a su reducido numero de parametros.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula: solo ruso.

## Casos de uso

- Experimentacion academica con modelos tiny: sirve para estudiar el comportamiento de SLM entrenados con presupuestos minimos y analizar sus fallos de coherencia en dialogos controlados.
- Demostraciones de inferencia en CPU o dispositivos de bajos recursos: con 34,62M de parametros y pesos en float32 (unos 140 MB), puede ejecutarse en Raspberry Pi o portatiles antiguos para probar pipelines de generacion.
- Pruebas de tokenizacion y formato de prompts: el formato `<|user|>...<|assistant|>` y los tokens especiales (BOS=0, EOS=7, PAD=1) permiten validar integraciones con `transformers` antes de escalar a modelos mayores.
- Generacion de respuestas coloquiales para bots de entretenimiento: su tono desenfadado encaja en prototipos de chatbots informales en ruso, siempre con supervision humana.
- Benchmark de referencia para tecnicas de cuantizacion: al ser tan pequeno, es util para comparar el impacto de GGUF frente a safetensors en calidad de salida.
- Educacion y divulgacion: permite explicar de forma tangible como funciona un transformer decoder-only y que limitaciones aparecen sin alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de validacion de 3,9494 en el paso 14.750.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 140 MB de pesos mas overhead de activaciones, inferior a 1 GB en total.
- VRAM estimada en cuantizacion de 8 bits: en torno a 40-50 MB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; funciona en GTX 1050, RTX 3050 o incluso en CPU.
- Cabe holgadamente en cualquier GPU consumer e integrada; tambien en CPU y en dispositivos tipo Raspberry Pi.
- Opciones de despliegue: `transformers` (referencia oficial), llama.cpp y Ollama mediante la version GGUF incluida en el repo; vLLM y TGI no estan validados en la informacion disponible.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de milisegundos en GPU y de decenas de milisegundos por token en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I.Good-1.4-mini | 34,62M | 1024 | Ruso | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 | Ingles (principalmente) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 | Multilingue | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Ingles | Apache 2.0 | Hugging Face |

I.Good-1.4-mini es entre 4 y 30 veces mas pequeno que las alternativas de la tabla, lo que explica su menor coherencia. Su ventaja diferencial es el soporte nativo de ruso y su huella de memoria, muy inferior a la de cualquier alternativa multilingue.

## Limitaciones y advertencias

- No es un asistente: no ha pasado por SFT ni por alineamiento, por lo que puede confundir roles, cortar ideas y producir respuestas vacias.
- No garantiza hechos, logica ni coherencia en respuestas largas.
- No recuerda dialogos extensos: el contexto de 1024 tokens limita severamente el seguimiento de conversaciones.
- No es adecuado para codigo, medicina, datos factuales ni entornos de produccion.
- Puede generar frases inapropiadas o groseras, segun advierte la propia model card.
- Sesgos conocidos: no documentados, pero al entrenarse con dialogos y Wikipedia en ruso puede reflejar sesgos presentes en esas fuentes.
- Riesgo de alucinacion elevado por su tamano y falta de alineamiento.
- La licencia Apache 2.0 permite uso comercial, pero la propia model card advierte que no se esperen "milagros" y desaconseja su uso en produccion.
- Existe una discrepancia entre los parametros declarados en la model card (34.615.680) y los del repo safetensors (40.907.136), que conviene verificar antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.4-mini

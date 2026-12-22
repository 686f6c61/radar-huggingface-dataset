# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_5e04822c

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup, especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. El checkpoint publicado corresponde a una variante pequena de 4,76 millones de parametros (etiquetada como 5m) entrenada bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, y este checkpoint concreto tiene d_model = 192.

El modelo resuelve la tarea de generacion de moleculas validas en notacion SMILES, un caso de uso habitual en descubrimiento de farmacos y diseno molecular asistido por IA. Su relevancia practica radica en que es lo bastante pequeno para ejecutarse en GPU de consumo y para ser ajustado con recursos limitados, y en que implementa un esquema muP que permite transferir hiperparametros entre anchuras de modelo sin reajustar la temperatura efectiva de los logits.

Es importante senalar que el checkpoint requiere aplicar un multiplicador de lectura muP (logit_mult = 384 / d_model = 2 en este caso) para que la temperatura efectiva de muestreo sea correcta; la model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin ese ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (familia NovoMolGen, parametrizacion muP) |
| Parametros totales | 4.755.840 (aproximadamente 4,76 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (modelo de dominio quimico; genera SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3 con 4,76 millones de parametros y anchura d_model = 192. Se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que implica que la capa de lectura (readout) debe escalarse con el factor logit_mult = 384 / d_model = 2 para mantener la temperatura efectiva correcta en el muestreo. Esta tecnica permite reutilizar hiperparametros de entrenamiento (tasa de aprendizaje, inicializacion, escalado de logits) entre modelos de distinta anchura, lo que facilita el escalado de la familia NovoMolGen.

La tokenizacion es atomwise sobre cadenas SMILES, es decir, el modelo procesa la representacion textual de moleculas dividida en atomos y simbolos quimicos. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El tag `pretrained` de la model card indica que se trata de un checkpoint base, no de un modelo ajustado con instrucciones.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante decodificacion autoregresiva.
- Modelado de lenguaje quimico de dominio especifico (distribucion de moleculas validas y plausibles).
- Punto de partida para ajuste fino en tareas de diseno molecular, filtrado o generacion condicionada.
- Compatible con el ecosistema transformers y con text-generation-inference (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte de carga mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado muP en la capa de lectura.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de librerias de moleculas candidatas: el modelo puede muestrear cientos o miles de cadenas SMILES para construir librerias virtuales que alimenten cribados virtuales o docking molecular, aprovechando su bajo coste computacional.
- Ajuste fino para quimica medicinal: al ser un checkpoint base de 4,76 M de parametros, es viable reentrenarlo en una unica GPU de consumo con datasets propios de moleculas bioactivas o series congenericas.
- Filtrado y priorizacion en pipelines de descubrimiento: puede integrarse como generador de propuestas dentro de un bucle de optimizacion (por ejemplo, generacion condicionada por prefijos SMILES que representen fragmentos o scaffolds).
- Investigacion en modelado de lenguaje quimico: su implementacion muP con d_base = 384 lo convierte en un banco de pruebas controlado para estudiar escalado de hiperparametros y transferencia entre anchuras.
- Educacion y prototipado: por su tamano reducido y licencia Apache 2.0, es adecuado para demos docentes sobre generacion molecular y tokenizacion atomwise.
- Generacion de datos sinteticos para aumentacion: puede producir moleculas sinteticas que complementen datasets reales en tareas de clasificacion o regresion molecular, siempre con validacion quimica posterior (validez SMILES, reglas de Lipinski, etc.).
- Integracion en servicios de inferencia: su compatibilidad con text-generation-inference y endpoints permite desplegarlo como microservicio interno de generacion molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32) para los 4,76 M de parametros; en fp16/bf16 aproximadamente 10 MB de pesos, mas el overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en CPU sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en portatiles integrados.
- Opciones de despliegue: transformers (carga obligatoria mediante `load_novomolgen` para aplicar el escalado muP), text-generation-inference segun los tags del Hub. No se documentan soportes para vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera una latencia muy baja y alto throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NovoMolGen qwen3 5m (este) | 4,76 M | No disponible | Apache 2.0 | Hugging Face (bisectgroup) | Requiere escalado muP en readout |
| Alternativas de generacion molecular SMILES | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos equivalentes de generacion molecular; se indica "no disponible" en lugar de inventar cifras.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (logit_mult = 384 / d_model = 2) produce logits con temperatura efectiva incorrecta y, por tanto, generaciones sesgadas o degeneradas. Es obligatorio cargar con `load_novomolgen`.
- Modelo de dominio quimico: no esta pensado para lenguaje natural; su uso fuera de SMILES o quimica molecular no esta soportado.
- No se documenta el numero de tokens de entrenamiento ni la composicion del dataset, por lo que no se puede evaluar el sesgo hacia ciertas familias quimicas o el sesgo de representacion.
- Riesgo de generar moleculas quimicamente invalidas o inestables: como cualquier modelo generativo de SMILES, la salida debe validarse con herramientas quimioinformaticas (RDKit, etc.) antes de cualquier uso experimental.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de calidad de generacion (validez, unicidad, novedad, distribucion) en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, pero conviene revisar la documentacion del proyecto NovoMolGen para condiciones adicionales.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en moleculas muy grandes o secuencias SMILES largas.
- El checkpoint tiene 12 descargas y 0 likes en el Hub, lo que sugiere un modelo muy reciente o poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_5e04822c
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos del proyecto NovoMolGen.

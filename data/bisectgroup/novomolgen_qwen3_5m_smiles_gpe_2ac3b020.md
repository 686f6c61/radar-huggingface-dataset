# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_2ac3b020

## Resumen

NovoMolGen_qwen3_5m_smiles_gpe_2ac3b020 es un checkpoint de un modelo de lenguaje químico de tipo causal (arquitectura Qwen3) especializado en generación de moléculas representadas como cadenas SMILES. Lo publica el usuario bisectgroup bajo el nombre de proyecto NovoMolGen y está pensado para tareas de diseño molecular generativo, no para conversación general.

El checkpoint tiene 4.922.304 parámetros totales (aproximadamente 5 millones) y un tamaño de repositorio de 0,3 GB. Se distribuye en formato safetensors con librería transformers y licencia Apache 2.0. Su rasgo técnico más distintivo es que se entrenó bajo maximal-update parameterization (muP) con ancho base d_base = 384, lo que obliga a aplicar un factor de escala en la lectura de logits (logit_mult = 384 / d_model = 2 para este checkpoint con d_model = 192) durante la inferencia.

Es relevante porque ejemplifica el uso de modelos de lenguaje pequeños (sub-10M parámetros) entrenados con muP para dominios científicos estrechos, donde el coste computacional es mínimo y la especialización en el formato SMILES sustituye a la escala. No obstante, la información pública disponible es muy escasa: no hay model card detallada, ni datos de entrenamiento, ni benchmarks, ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (según tags del Hub) |
| Parametros totales | 4.922.304 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración reducida (d_model = 192, según se deduce del factor logit_mult = 384 / 192 = 2 indicado en la model card). Se entrenó bajo maximal-update parameterization (muP) con ancho base d_base = 384, una técnica que permite transferir hiperparámetros óptimos entre anchos de modelo y que en este caso exige escalar los logits de salida por 384 / d_model durante la inferencia para mantener la temperatura efectiva correcta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente indica que es un checkpoint preentrenado de un "chemical language model" y que la carga debe hacerse mediante la función load_novomolgen, que instala automáticamente el hook de escalado muP en la lectura de logits. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto especializada en representaciones SMILES de moléculas.
- Generación molecular condicionada (el nombre del checkpoint incluye "gpe", aunque no se detalla su significado en la información disponible).
- Modelado de lenguaje causal sobre secuencias químicas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (el dominio es notación química, no lenguaje natural).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de bibliotecas de moléculas candidatas: el modelo puede muestrear cadenas SMILES válidas para alimentar cribados virtuales en descubrimiento de fármacos, aprovechando su especialización en el formato químico.
- Filtrado y priorización en pipelines de quimioinformática: al ser un modelo de 5M parámetros, puede ejecutarse en CPU o GPU de gama baja para puntuar o generar variantes dentro de un flujo automatizado.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moléculas sintéticas como datos de entrenamiento para modelos de QSAR o de predicción de toxicidad.
- Exploración de espacio químico en entornos con recursos limitados: su tamaño reducido permite desplegarlo en portátiles o entornos embebidos donde modelos de miles de millones de parámetros no son viables.
- Prototipado de investigación en generación molecular: sirve como línea base reproducible (licencia Apache 2.0) para comparar técnicas de entrenamiento como muP frente a parametrizaciones estándar.
- Integración en servicios de text-generation-inference: los tags del Hub indican compatibilidad con TGI y endpoints, lo que facilita exponerlo como API interna para experimentos de generación molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (5M parámetros en fp32 ocupan unos 20 MB de pesos, más overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU moderna es sobrada; también es viable en CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso iGPU) y en Raspberry Pi o similares.
- Opciones de despliegue: transformers (carga obligatoria mediante load_novomolgen para aplicar el escalado muP), text-generation-inference según los tags del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. Por el tamaño, se espera latencia de milisegundos por token en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_gpe_2ac3b020 | 4,9M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos de química molecular pequeños (p. ej. ChemGPT, MolGPT) | del orden de 10M-100M | no disponible | variable | Hugging Face / GitHub |
| Modelos de lenguaje generales pequeños (p. ej. Qwen3 pequeños) | cientos de millones a miles de millones | variable | variable | Hugging Face |

La comparación cuantitativa no está disponible: no hay benchmarks publicados del modelo ni datos de rendimiento de los alternativos en la información proporcionada. La principal diferencia cualitativa es la especialización en SMILES y el uso de muP con escalado de logits, que exige un cargador específico.

## Limitaciones y advertencias

- La model card advierte explícitamente de que no se debe muestrear con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador muP (logit_mult = 2 en este checkpoint); hacerlo produce una temperatura efectiva incorrecta y, por tanto, muestras de baja calidad.
- No hay información sobre sesgos, datos de entrenamiento ni procedencia del corpus, lo que impide evaluar sesgos químicos o de otro tipo.
- Riesgo de alucinación: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas no sintetizables; se requiere validación con herramientas de quimioinformática (por ejemplo, RDKit) antes de cualquier uso real.
- No se declaran idiomas soportados; el modelo está orientado a notación SMILES, no a texto en lenguaje natural.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar los términos del proyecto NovoMolGen por si existen condiciones adicionales no reflejadas en el Hub.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay evidencia pública de validación por terceros.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de secuencias SMILES largas (moléculas grandes).

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_2ac3b020
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

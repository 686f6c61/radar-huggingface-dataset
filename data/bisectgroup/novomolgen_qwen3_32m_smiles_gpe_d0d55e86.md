# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_d0d55e86

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_d0d55e86 es un checkpoint preentrenado de un modelo de lenguaje químico de tipo causal (text-generation) desarrollado por bisectgroup, basado en la arquitectura Qwen3 con aproximadamente 32,3 millones de parámetros. Su propósito es la generación de moléculas representadas en formato SMILES, lo que lo convierte en una herramienta específica para diseño molecular asistido por IA en el ámbito de la química computacional.

El modelo se ha entrenado bajo la parametrización de actualización máxima (muP, maximal-update parameterization) con un ancho base de `d_base = 384`, un esquema que permite transferir hiperparámetros entre anchos de red. Para este checkpoint concreto, `d_model = 384`, por lo que el multiplicador de lectura (`logit_mult = 384 / d_model`) resulta igual a 1, aunque el autor advierte explícitamente que la carga debe realizarse mediante la función `load_novomolgen` para instalar correctamente el hook de escalado del readout.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 y es compatible con text-generation-inference y endpoints. Su relevancia radica en que ofrece una alternativa ligera y de código abierto para tareas de generación molecular, dentro de la familia NovoMolGen, con un tamaño que permite ejecución en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal basado en Qwen3 |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con aproximadamente 32,3 millones de parámetros y un ancho de modelo `d_model = 384`. Se ha entrenado bajo parametrización muP (maximal-update parameterization), una técnica que permite escalar hiperparámetros de forma consistente al variar el ancho de la red. En concreto, el readout de logits requiere un multiplicador `logit_mult = 384 / d_model`, que en este checkpoint vale 1 al coincidir `d_model` con el ancho base.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá del esquema muP y del pipeline de carga `load_novomolgen`. El dominio de entrenamiento es la generación de cadenas SMILES para moléculas, lo que implica que el modelo está especializado en la sintaxis y distribución de representaciones moleculares en lugar de lenguaje natural general.

## Capacidades

- Generación de cadenas SMILES correspondientes a moléculas, orientada a tareas de diseño molecular.
- Modelado de lenguaje causal sobre secuencias químicas en formato SMILES.
- Carga mediante `load_novomolgen`, que instala automáticamente el hook de escalado muP del readout.
- Compatibilidad con la librería transformers y con text-generation-inference.
- Compatibilidad con endpoints (endpoints_compatible según los tags del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multimodalidad en la información disponible.
- No se documentan capacidades multilingües; el modelo opera sobre representaciones SMILES, no sobre texto en lenguaje natural.

## Casos de uso

- Generación de bibliotecas moleculares virtuales: el modelo puede muestrear cadenas SMILES válidas para construir conjuntos de moléculas candidatas que después se filtran mediante descriptores fisicoquímicos o modelos de docking.
- Filtrado y priorización en cribado virtual: dado un contexto o prefijo de SMILES, el modelo puede completar estructuras coherentes con la sintaxis química, sirviendo como generador de propuestas en pipelines de descubrimiento de fármacos.
- Exploración de espacio químico en investigación académica: con solo 32,3 millones de parámetros, es adecuado para experimentos reproducibles en entornos con recursos limitados, como universidades o laboratorios con GPU de gama media.
- Generación condicionada por prefijos estructurales: al ser un modelo causal, permite continuar secuencias SMILES parciales, lo que resulta útil para tareas de decoración o optimización de fragmentos moleculares.
- Integración en pipelines de quimioinformática: puede desplegarse mediante text-generation-inference o endpoints y consumirse como servicio de generación de SMILES dentro de flujos automatizados de diseño molecular.
- Investigación sobre parametrización muP: al ser un checkpoint entrenado con muP y con un `d_model` igual al ancho base, puede servir como referencia para estudiar la transferencia de hiperparámetros entre anchos de red en modelos de dominio químico.
- Prototipado de modelos de lenguaje químicos: su tamaño reducido facilita el ajuste fino y la experimentación rápida en tareas downstream de química computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32,3 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 129 MB solo para los pesos; en fp16/bf16 unos 65 MB. Con cuantización de 8 bits o 4 bits el consumo sería aún menor, aunque no se documentan formatos de cuantización específicos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en fp16, incluyendo GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090. También puede ejecutarse en CPU para pruebas puntuales.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño reducido del modelo.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference y endpoints compatibles según los tags del Hub. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de la misma categoría (modelos de lenguaje químicos para generación de SMILES) ni de sus parámetros, contexto, rendimiento o licencia. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- El modelo debe cargarse mediante `load_novomolgen` para aplicar correctamente el escalado muP del readout; usar `AutoModelForCausalLM` directamente sin el multiplicador puede producir temperaturas efectivas incorrectas en anchos distintos de `d_model = 384`.
- Es un modelo de dominio específico (SMILES); no está diseñado para generación de texto en lenguaje natural general ni se documentan capacidades multilingües.
- No se documentan sesgos conocidos ni evaluación de riesgos de alucinación en la información disponible; en el contexto químico, las cadenas SMILES generadas deben validarse sintácticamente y mediante herramientas de quimioinformática antes de su uso.
- No se especifica la longitud de contexto soportada, lo que limita planificar tareas que requieran secuencias largas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto NovoMolGen y del código de carga asociado.
- El modelo tiene un número muy bajo de descargas (20) y ningún like en el Hub, lo que sugiere escasa validación comunitaria; conviene evaluar su calidad empíricamente antes de usarlo en producción.
- No se documentan formatos de cuantización ni soporte confirmado en motores de inferencia alternativos como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_d0d55e86
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

# bisectgroup/NovoMolGen_qwen3_157m_safe_gpe_8df5ee8d

## Resumen

NovoMolGen_qwen3_157m_safe_gpe_8df5ee8d es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) de la familia NovoMolGen, desarrollado por bisectgroup. Emplea una arquitectura transformer basada en Qwen3 y esta orientado a la generacion de moleculas representadas como texto (SMILES u otras notaciones quimicas), un caso de uso de diseno molecular asistido por IA.

El modelo tiene 158.906.112 parametros (aproximadamente 157M) y una dimension de modelo (`d_model`) de 768, entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. La longitud de contexto, los idiomas soportados y los datos de entrenamiento no estan disponibles en la informacion proporcionada.

Su relevancia radica en que es un modelo pequeno y ligero, con licencia Apache 2.0, pensado para tareas de generacion molecular y quimica computacional, y que requiere un procedimiento de carga especifico (`load_novomolgen`) para aplicar correctamente el escalado de logits de muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3) |
| Parametros totales | 158.906.112 (~157M) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 768 |
| Anchura base muP (d_base) | 384 |
| Multiplicador de logits (logit_mult) | 0.5 (384 / 768) |
| Libreria | transformers |
| Tamano del repositorio | 5.7 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de la familia Qwen3, con 158.906.112 parametros y `d_model = 768`. Fue entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, los logits de salida deben escalarse mediante `logits = raw_logits * (384.0 / d_model)`; para este checkpoint, `logit_mult = 384 / 768 = 0.5`.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que los logits a anchuras `d_model != 384` tendrian una temperatura efectiva incorrecta. El procedimiento recomendado es cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto orientada a quimica y generacion molecular (etiquetas `chemistry`, `molecular-generation`).
- Generacion de representaciones moleculares como texto (SMILES u otras notaciones quimicas).
- Modelo de lenguaje causal de la familia Qwen3 con pipeline `text-generation`.
- Compatible con `text-generation-inference` y `endpoints_compatible` segun las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede generar cadenas SMILES validas que sirvan como punto de partida para pipelines de cribado in silico en descubrimiento de farmacos.
- Aumento de datos quimicos: generar variantes moleculares sinteticas para ampliar conjuntos de datos de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Exploracion de espacio quimico en diseno de materiales: proponer estructuras candidatas para materiales organicos, polimeros o disolventes dentro de un flujo de optimizacion.
- Fine-tuning especifico de dominio: al ser un checkpoint preentrenado de 157M con licencia Apache 2.0, sirve como base para ajuste fino supervisado en tareas quimicas concretas (generacion condicionada a propiedades, reacciones, etc.).
- Prototipado rapido en entornos con recursos limitados: su tamano reducido permite desplegarlo en GPU de consumo para experimentos de investigacion.
- Integracion en pipelines de generacion condicionada: combinado con modelos de prediccion de propiedades, puede usarse en bucles de generacion-filtrado para proponer moleculas que cumplan restricciones.
- Educacion e investigacion en quimica computacional: modelo ligero para demostrar tecnicas de modelado de lenguaje aplicadas a notaciones moleculares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 158.906.112 parametros, en precision FP16/BF16 los pesos ocupan aproximadamente 0.3 GB; en FP32, aproximadamente 0.6 GB. El tamano del repositorio es de 5.7 GB, lo que sugiere que puede incluir multiples ficheros o artefactos adicionales.
- GPU recomendadas: no disponible en la informacion. Por tamano, el modelo cabe holgadamente en GPU de consumo como RTX 3090, RTX 4090 o superiores, asi como en A100, H100 y GPU de gama media.
- Cabe en consumer GPU: si, por el numero de parametros (~157M), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: `transformers` (via `load_novomolgen`), `text-generation-inference` (segun etiquetas del Hub). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia Qwen3 con ~157M de parametros, pero no se han facilitado resultados que permitan compararlo con alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_safe_gpe_8df5ee8d | 158.906.112 | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere aplicar el escalado de lectura muP (`logit_mult = 0.5` para `d_model = 768`); muestrear con `AutoModelForCausalLM` sin el hook produce logits con temperatura efectiva incorrecta.
- La carga recomendada es mediante `load_novomolgen`; no se garantiza el comportamiento correcto con carga directa.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales en la informacion disponible.
- El modelo esta especializado en generacion molecular; su uso fuera de dominio quimico no esta documentado.
- No se han publicado benchmarks que permitan evaluar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_safe_gpe_8df5ee8d
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

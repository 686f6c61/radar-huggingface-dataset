# bisectgroup/NovoMolGen_qwen3_0_5m_selfies_atomwise_376ccb73

## Resumen

NovoMolGen (`qwen3`) es un checkpoint preentrenado de un modelo de lenguaje químico orientado a la generación de moléculas, desarrollado por bisectgroup. El modelo emplea una arquitectura Qwen3 (transformer causal) y está entrenado sobre representaciones SELFIES con tokenización atomwise, es decir, token a nivel de átomo sobre cadenas SELFIES, lo que permite generar moléculas válidas de forma más robusta que con representaciones SMILES. El checkpoint concreto tiene 770.880 parámetros totales y una dimensión de modelo (`d_model`) de 64.

Su relevancia radica en dos aspectos: por un lado, aplica la parametrización maximal-update (muP) con ancho base `d_base = 384`, una técnica que permite transferir hiperparámetros óptimos entre anchos de modelo y escalar de forma predecible; por otro, es un ejemplo de modelo de dominio científico muy pequeño (menos de un millón de parámetros) entrenado con infraestructura estándar de Hugging Face (`transformers`, safetensors), lo que facilita su despliegue en entornos con recursos muy limitados.

El checkpoint se publica bajo licencia Apache 2.0 y está etiquetado para generación de texto y generación molecular. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 |
| Parametros totales | 770.880 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal con mecanismo de atención estándar, configurado con una dimensión de modelo `d_model = 64`. Se entrena bajo parametrización maximal-update (muP) con ancho base `d_base = 384`, lo que implica que la capa de salida (readout) debe escalarse mediante el multiplicador `logit_mult = 384 / d_model`. Para este checkpoint, `logit_mult = 384 / 64 = 6`.

La tokenización es atomwise sobre cadenas SELFIES (representación de moléculas en forma de cadena de texto con garantía de validez química). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el uso de muP para permitir escalado controlado de hiperparámetros entre distintos anchos de modelo dentro de la familia NovoMolGen.

## Capacidades

- Generación de texto en el dominio de la química, específicamente generación de moléculas representadas como cadenas SELFIES.
- Generación de moléculas válidas gracias a la tokenización atomwise sobre SELFIES.
- Compatibilidad con el ecosistema `transformers` y con text-generation-inference (etiqueta `endpoints_compatible`).
- Soporte de carga mediante la utilidad `load_novomolgen`, que instala automáticamente el hook de escalado muP del readout.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de librerías moleculares para cribado virtual: el modelo puede muestrear cadenas SELFIES que se convierten en moléculas válidas, útiles como punto de partida para cribado en descubrimiento de fármacos o materiales.
- Filtrado y priorización de candidatos: integrar el modelo en un pipeline que genere moléculas y las evalúe con descriptores químicos o modelos de propiedad para reducir el espacio de búsqueda.
- Prototipado de modelos químicos pequeños: al tener menos de un millón de parámetros, sirve como banco de pruebas para experimentos de muP, tokenización atomwise o estrategias de muestreo en entornos de bajo coste.
- Educación e investigación reproducible: el checkpoint permite reproducir experimentos de generación molecular con infraestructura mínima (CPU o una GPU consumer).
- Generación condicionada por prefijo: al ser un modelo causal, puede utilizarse para completar fragmentos SELFIES iniciales y explorar derivados estructurales alrededor de un núcleo dado.
- Integración en servicios de inferencia ligeros: su tamaño reducido y la compatibilidad con text-generation-inference permiten desplegarlo como endpoint de generación en entornos con recursos limitados.
- Estudio de escalado con muP: comparar el comportamiento de este checkpoint (`d_model = 64`) con otros anchos de la familia NovoMolGen para validar la transferencia de hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa (menos de 1 millón de parámetros), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos unos cientos de MB de VRAM libre; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo (por ejemplo, GTX 1060, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: `transformers` con la utilidad `load_novomolgen` del repositorio del autor; text-generation-inference (etiqueta `endpoints_compatible`). No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI más allá de la etiqueta mencionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas de la misma categoría (modelos de generación molecular con tokenización SELFIES o SMILES). Los datos disponibles no incluyen benchmarks ni especificaciones de modelos comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 0.5M (este) | 770.880 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint requiere aplicar el multiplicador muP del readout (`logit_mult = 384 / 64 = 6`). Si se carga directamente con `AutoModelForCausalLM` sin el hook de escalado, las logits tendrán una temperatura efectiva incorrecta y el muestreo será defectuoso.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación química (generación de moléculas no sintetizables o inestables) ni límites de contexto.
- No se dispone de información sobre idiomas soportados; el dominio es exclusivamente químico (SELFIES).
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta restricciones adicionales ni garantías sobre la validez química de las moléculas generadas.
- Al tratarse de un modelo de menos de un millón de parámetros, su capacidad de generalización química es limitada en comparación con modelos de mayor escala; debe validarse empíricamente antes de usarlo en producción.
- No se dispone de información sobre el dataset de entrenamiento ni sobre procesos de alineación, lo que dificulta evaluar su cobertura química.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_selfies_atomwise_376ccb73
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

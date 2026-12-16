# bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_4e3a06c3

## Resumen

NovoMolGen es un modelo de lenguaje químico especializado en generación de moléculas, desarrollado por bisectgroup. Se trata de un checkpoint preentrenado de la familia NovoMolGen con arquitectura Qwen3, orientado a la generación de representaciones SMILES mediante un esquema de tokenización atomwise (token a nivel de átomo). Con 70.202.240 parámetros totales (aproximadamente 71 millones), es un modelo compacto pensado para tareas de química computacional y diseño molecular generativo.

El modelo se entrena bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una decisión técnica que permite transferir hiperparámetros entre distintos tamaños de modelo de la familia. Para este checkpoint concreto, `d_model = 512`, lo que implica un multiplicador de lectura `logit_mult = 384 / 512 = 0.75` que debe aplicarse obligatoriamente al muestrear; de lo contrario, la temperatura efectiva de los logits será incorrecta.

Su relevancia radica en su especialización: frente a modelos generalistas, NovoMolGen está entrenado específicamente sobre SMILES con tokenización atomwise, lo que lo hace adecuado para pipelines de generación molecular, cribado virtual y exploración de espacio químico. La licencia Apache 2.0 facilita su integración en entornos comerciales y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 70.202.240 (~71 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only basada en Qwen3, con `d_model = 512` y 70,2 millones de parámetros. La tokenización es atomwise sobre representaciones SMILES, lo que implica que cada token corresponde a un átomo o símbolo químico relevante en la cadena SMILES, en lugar de una tokenización subword convencional orientada a lenguaje natural.

El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`. Esta parametrización permite escalar hiperparámetros de forma consistente entre checkpoints de distinto tamaño dentro de la familia NovoMolGen. Como consecuencia técnica, la lectura de logits requiere un multiplicador `logit_mult = 384 / d_model`; para este checkpoint (`d_model = 512`), el factor es 0,75. El autor advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar este escalado, ya que la temperatura efectiva de los logits sería incorrecta. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala automáticamente el hook de escalado de lectura muP. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de cadenas SMILES válidas para representar moléculas.
- Tokenización atomwise orientada a química computacional.
- Modelado de lenguaje autoregresivo sobre secuencias químicas.
- Compatibilidad con la librería `transformers` y con text-generation-inference (endpoints_compatible).
- Carga mediante utilidades específicas (`load_novomolgen`) que aplican el escalado muP de logits.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No se documentan capacidades multilingües de lenguaje natural; el dominio es exclusivamente químico.

## Casos de uso

- Generación de moléculas candidatas para cribado virtual: el modelo puede muestrear SMILES válidos que sirvan como punto de partida para pipelines de docking molecular y evaluación de propiedades farmacocinéticas.
- Exploración de espacio químico en diseño de fármacos: al estar especializado en SMILES con tokenización atomwise, permite generar variantes estructurales alrededor de scaffolds conocidos.
- Aumento de datos para entrenamiento de modelos predictivos: puede generar conjuntos sintéticos de SMILES para ampliar datasets de propiedades moleculares.
- Optimización molecular guiada: integrado en bucles de generación-evaluación donde un oráculo de propiedades filtra las moléculas generadas y se reinyectan prefijos válidos.
- Diseño de materiales y polímeros: generación de cadenas SMILES para explorar formulaciones en química de materiales.
- Educación e investigación en química computacional: modelo ligero (~71 M parámetros) apto para experimentación académica en generación molecular con recursos limitados.
- Integración en servicios de inferencia de texto: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio HTTP para aplicaciones de química asistida por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 140 MB para pesos (70,2 M × 2 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB en GPU consumer.
- El tamaño del repositorio es de 2,0 GB, lo que sugiere que puede incluir múltiples artefactos o checkpoints auxiliares además de los pesos principales.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- GPU recomendadas: no se requieren GPU de datacenter; A100/H100 son innecesarias para este tamaño, aunque pueden usarse para batched inference de alto throughput.
- Opciones de despliegue: `transformers` con `load_novomolgen`, text-generation-inference (endpoints_compatible), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| NovoMolGen qwen3 71m (este) | ~71 M | no disponible | Apache 2.0 | Generacion molecular SMILES atomwise |
| Modelos quimicos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; no se han identificado alternativas concretas con datos verificables en la información disponible.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 512 = 0.75`; hacerlo produce temperaturas efectivas incorrectas y muestras de baja calidad. Es imprescindible cargar mediante `load_novomolgen`.
- **Dominio restringido**: el modelo está entrenado exclusivamente para química (SMILES); no es un modelo de lenguaje general y no debe usarse para tareas de texto natural.
- **Riesgo de alucinación química**: como todo modelo generativo, puede producir SMILES sintácticamente inválidos o moléculas químicamente inestables; se requiere validación con herramientas como RDKit antes de uso en producción.
- **Sin información de sesgos**: no se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- **Longitud de contexto no documentada**: se desconoce la ventana máxima de contexto, lo que limita la planificación de generaciones largas.
- **Licencia Apache 2.0**: permite uso comercial con atribución y sin restricciones copyleft, pero se recomienda revisar los términos completos.
- **Sin benchmarks publicados**: no hay métricas de rendimiento verificables en la información disponible, por lo que la evaluación comparativa debe realizarse por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_71m_smiles_atomwise_4e3a06c3
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

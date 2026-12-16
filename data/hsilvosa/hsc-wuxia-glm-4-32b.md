# hsilvosa/hsc-wuxia-glm-4-32b

## Resumen

HSC Wuxia GLM-4-32B es un adaptador LoRA entrenado sobre el modelo base GLM-4-32B-0414 (zai-org) para la traducción de chino a inglés de literatura wuxia y xianxia. Lo desarrolla hsilvosa como parte de un Trabajo de Fin de Grado en Ingeniería de Datos de la Universidade da Coruña, titulado "Enfoques de traducción automática con modelos de lenguaje en obras wuxia". El adaptador pesa 0,3 GB y se distribuye como módulo PEFT que debe cargarse sobre los pesos completos del modelo base de 32 000 millones de parámetros.

El problema que resuelve es la baja calidad de la traducción automática genérica en un dominio muy específico: novelas web chinas de artes marciales y fantasía inmortal, con terminología propia, nombres propios y registros literarios particulares. El ajuste fino mediante QLoRA mejora de forma medible las métricas de traducción respecto al modelo base en el conjunto de prueba de la tesis (por ejemplo, SacreBLEU pasa de 9,57 a 13,52 en configuración zero-shot con prompt base).

Es relevante ahora porque demuestra un patrón práctico de especialización de bajo coste: adaptar un modelo de 32B con QLoRA (rango 16, 4-bit NF4) para una tarea de nicho, con licencia MIT y código de entrenamiento y evaluación público en GitHub. El contexto máximo de entrenamiento fue de 512 tokens, lo que condiciona su uso a fragmentos de texto relativamente cortos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only GLM-4-32B-0414; QLoRA 4-bit NF4 con cómputo BF16 |
| Parametros totales | 32 000 millones en el modelo base; adaptador LoRA de rango 16 (tamaño de repo 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el entrenamiento usó secuencias de 512 tokens |
| Tipos de cuantizacion | El adaptador se entrenó con QLoRA 4-bit NF4; el modelo base puede cuantizarse aparte (no se detalla) |
| Idiomas soportados | Chino a inglés (tarea de traducción); lista oficial de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA); requiere cargar el modelo base zai-org/GLM-4-32B-0414 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre GLM-4-32B-0414, un transformer decoder-only de 32 000 millones de parámetros. El ajuste fino se realizó con QLoRA: cuantización 4-bit NF4 del base con cómputo en BF16, optimizador Paged AdamW de 32 bits, rango LoRA r=16, alpha=32, dropout 0,05 y módulos objetivo en todas las capas lineales de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj). Se entrenó durante 1 época con learning rate 2e-4, batch por dispositivo 1, acumulación de gradiente 64 (batch efectivo 64) y longitud máxima de secuencia de 512 tokens.

El conjunto de entrenamiento es un corpus paralelo chino-inglés de wuxia/xianxia de elaboración propia para la tesis, no distribuido públicamente por restricciones de derechos de autor literarios. No se especifica el número de tokens ni la composición exacta del dataset. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre pares de traducción. La innovación técnica principal es el propio proceso de especialización por dominio con PEFT de bajo coste, más que cambios en la arquitectura del modelo base.

## Capacidades

- Traducción de chino a inglés de textos literarios wuxia y xianxia (novelas web, fragmentos narrativos).
- Generación de texto condicionada por prompt de traducción; el modelo base aporta capacidades generales de generación y razonamiento.
- Soporte multilingüe limitado a la dirección chino→inglés en el dominio ajustado; no se documentan otras direcciones.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking).
- El adaptador debe combinarse con el modelo base; no funciona de forma autónoma.

## Casos de uso

- Traducción de novelas web wuxia/xianxia: traducir capítulos o fragmentos del chino al inglés con terminología especializada, aprovechando el ajuste de dominio para mejorar SacreBLEU y METEOR frente al modelo base.
- Localización editorial asistida: generar borradores de traducción para revisión humana en editoriales o plataformas de ficción asiática, reduciendo el coste de traducción manual.
- Investigación en traducción automática de dominio literario: usar el adaptador y su pipeline como referencia reproducible para experimentos de PEFT en corpus paralelos de nicho.
- Construcción de corpus y evaluación: emplear el modelo para pre-anotar pares chino-inglés y medir métricas (SacreBLEU, chrF2, ROUGE-L, METEOR, COMET) en nuevos conjuntos de prueba.
- Herramientas para lectores y fans: integrar el adaptador en aplicaciones de lectura que ofrezcan traducción automática de pasajes concretos de novelas chinas.
- Prototipado de especialización con QLoRA: servir de plantilla para adaptar GLM-4-32B a otros dominios literarios o técnicos con presupuesto de cómputo moderado (un solo epoch, rango 16).

## Benchmarks y rendimiento

Evaluación en el conjunto de prueba paralelo wuxia de la tesis (chino→inglés), configuración Prompt 0 (baseprompt), 0-shot:

| Metrica | Modelo base (GLM-4-32B-0414) | Adaptador (hsc-wuxia-glm-4-32b) | Delta |
|---|---|---|---|
| SacreBLEU | 9,57 | 13,52 | +3,95 |
| chrF2 | 36,27 | 39,94 | +3,67 |
| ROUGE-L (F1) | 39,47 | 41,15 | +1,68 |
| METEOR | 38,97 | 45,27 | +6,30 |
| COMET | 72,49 | 72,38 | -0,11 |

Con prompting académico/estructurado (acadprompt), el adaptador alcanza 24,20 SacreBLEU y 78,52 COMET según la tesis. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32B en BF16 requiere del orden de 64 GB de VRAM; en cuantización 4-bit, aproximadamente 16-20 GB, más el pequeño adaptador LoRA (0,3 GB). No se proporcionan cifras oficiales.
- GPU recomendadas: A100 80 GB o H100 para BF16; para cuantización 4-bit, GPUs con 24 GB o más (RTX 4090, A6000) pueden ser suficientes, aunque no se documenta oficialmente.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 (24 GB) con cuantización 4-bit; no confirmado en la información disponible.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); vLLM, llama.cpp, Ollama o TGI no se mencionan explícitamente para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hsc-wuxia-glm-4-32b (este) | 32B base + LoRA r16 | No disponible (entrenado a 512) | Traducción chino→inglés wuxia/xianxia | MIT | Hugging Face (15 descargas) |
| GLM-4-32B-0414 (base) | 32B | No disponible | Modelo generalista | No disponible | Hugging Face (zai-org) |
| Modelos de traducción genéricos (p. ej. NLLB, M2M-100) | Variable (hasta ~54B en M2M-100) | No disponible | Traducción multilingüe general | Variable | Públicos |

No se dispone de comparativas cuantitativas con otros adaptadores de traducción wuxia en la información proporcionada. Frente al modelo base, el adaptador mejora SacreBLEU, chrF2, ROUGE-L y METEOR, con un ligero descenso en COMET (-0,11).

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere descargar y cargar GLM-4-32B-0414, con el coste de cómputo y almacenamiento asociado.
- Entrenado con longitud máxima de 512 tokens; textos más largos pueden degradar la calidad o requerir troceado.
- El corpus de entrenamiento es privado y no verificable públicamente; no se conoce su tamaño ni su composición exacta.
- El ajuste se hizo en una sola época y con un único dominio; puede haber sobreajuste al estilo del corpus de la tesis.
- Riesgo de alucinación y de omisiones en nombres propios, términos de artes marciales o referencias culturales, habitual en traducción automática literaria.
- No se documentan sesgos específicos, pero el modelo base puede arrastrar sesgos de sus datos de preentrenamiento.
- Licencia MIT para el adaptador; el uso del modelo base queda sujeto a la licencia de zai-org/GLM-4-32B-0414, no detallada aquí.
- Solo se documenta la dirección chino→inglés; no hay garantías para otros pares de idiomas.
- El repositorio tiene muy pocas descargas (15) y ningún like; no hay evidencia de uso en producción ni mantenimiento continuado.
- La evaluación se limita al conjunto de prueba de la tesis; no hay benchmarks estándar independientes.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/hsc-wuxia-glm-4-32b
- Modelo base: https://huggingface.co/zai-org/GLM-4-32B-0414
- Repositorio GitHub del proyecto: https://github.com/hsilvosa/hsc-mtl-wuxia

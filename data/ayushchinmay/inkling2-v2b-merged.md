# ayushchinmay/inkling2-v2b-merged

## Resumen

Inkling2-v2b-merged es un checkpoint de pesos completos resultante de fusionar (merge) un adaptador LoRA sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo publica el equipo After-Hours Team (Ayush Chinmay y Vigneshwer Ramamoorthi) como submission bloqueada para la competicion White Circle Halo, en la pista `ft-inkling`. No es un modelo entrenado desde cero, sino un ajuste fino supervisado (SFT) en dos etapas centrado exclusivamente en las proyecciones de atencion del text tower, orientado a mejorar capacidades de codificacion agentica y uso de herramientas.

El modelo base Inkling-2-Mini es un transformer con arquitectura MoE (mezcla de expertos) y torre de texto con sesgo de posicion relativa, disenado para tareas image-text-to-text. El checkpoint pesa unos 26.400 millones de parametros totales (26.388.646.440 segun safetensors), ocupa 19,6 GB en el repositorio y se distribuye en safetensors con cuantizacion de 8 bits (modelopt). La licencia es Apache 2.0.

Su relevancia es acotada: se trata de un artefacto de competicion con un conjunto de datos de entrenamiento pequeno (576 filas) y un alcance de ajuste muy restringido (120 claves de atencion), pero documenta con detalle poco habitual la receta de entrenamiento, la integridad del merge y una tabla de benchmarks con comparacion frente al modelo base. Resulta util como referencia metodologica para quien quiera reproducir ajustes LoRA sobre modelos MoE cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de texto y torre de vision (image-text-to-text); sesgo de posicion relativa en atencion |
| Parametros totales | 26.388.646.440 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (modelopt); expertos empaquetados en NVFP4/MXFP8 segun la model card; pesos de atencion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con pipeline `image-text-to-text`, es decir, combina una torre de texto y una torre de vision. La atencion del text tower incorpora un sesgo de posicion relativa (`relative_position_bias`) ademas de las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. El checkpoint hereda del base los expertos empaquetados en NVFP4/MXFP8, que no se descomprimen ni reescriben durante el merge.

El ajuste fino se hizo en dos etapas de SFT con LoRA restringido a las cinco proyecciones de atencion por capa (24 capas x 5 = 120 claves). La etapa 1 uso 66 filas durante 3 epocas con LR 1e-4 (27 pasos, perdida final 0,3181); la etapa 2 arranco desde el checkpoint fusionado de la etapa 1 y uso 510 filas durante 1 epoca con LR 3e-5 (64 pasos, perdida final 0,1148). Los hiperparametros fueron `r=16`, `lora_alpha=32`, `lora_dropout=0.0`, sin RS-LoRA, con 7,7 millones de parametros de adaptador por etapa y semilla 37. Cada etapa se fusiono con el merge en streaming de Halo 1.3.0, que solo modifica las proyecciones de atencion en BF16 y deja intactos los expertos cuantizados. El merge se valido con una comprobacion de redondeo round-to-nearest-even (RNE): 120/120 claves interpoladas, 0 cambios en claves no de atencion, 53,86 % de elementos modificados y norma de Frobenius total de 1,7221, por encima del suelo de truncamiento BF16 de 0,356.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Codificacion agentica: resolucion de tareas de programacion y reparacion de codigo.
- Uso de herramientas (tool calling / function calling).
- Razonamiento multi-paso orientado a agentes.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion.

## Casos de uso

- Generacion de codigo en produccion: el modelo muestra mejoras sustanciales en MBPP+ (68,5 % frente a 56,9 % del base) y HumanEval+ (72,0 % frente a 56,7 %), lo que lo hace util para autocompletado y sintesis de funciones en pipelines de CI/CD.
- Agentes de codificacion autonomos: la mejora en la suite Repo (70,0 % frente a 20,0 % del base) indica capacidad para resolver tareas sobre variantes de plantilla de repositorio, adecuada para agentes que navegan y editan codigo.
- Evaluacion de expresiones y razonamiento sobre codigo: CRUXEval-O al 89,0 % y CRUXEval-I al 67,8 % lo hacen apto para tareas de prediccion de salida y entrada de fragmentos de codigo.
- Asistentes con tool calling: el ajuste incluye datos de uso de herramientas, por lo que puede integrarse en orquestadores que requieran invocar funciones externas.
- Revision de seguridad de codigo basica: la suite Basic Security sube al 78,9 % frente al 70,5 % del base, util para filtros preliminares de vulnerabilidades en revisiones automatizadas.
- Tareas multimodales image-text-to-text: al heredar la torre de vision del base, puede emplearse en escenarios que combinen imagenes y texto, aunque el ajuste se centro en el text tower.
- Prototipado e investigacion de ajuste fino: sirve como referencia reproducible (receta y dataset publicados) para estudiar el efecto de LoRA restringido a atencion sobre modelos MoE cuantizados.

## Benchmarks y rendimiento

Resultados de la model card. Stock = modelo base sin adaptador; v2b = este checkpoint (B200); repro = reproduccion en RTX PRO 6000.

| Suite | Stock | v2b (champion) | v2b-repro |
|---|---|---|---|
| Coding /24 (semillas 37/107/271) | 30,5 % ± 6,4 pp | 87,5 % (21/24) | 93,1 % (22,33/24) |
| MBPP base /378 | 63,8 % | 78,6 % (297/378) | 80,2 % (303/378) |
| MBPP+ /378 | 56,9 % | 68,5 % (259/378) | 70,1 % (265/378) |
| HumanEval+ /164 | 56,7 % (93/164) | 72,0 % (118/164) | 64,6 % (106/164) |
| CRUXEval-O /800 | 86,5 % (692/800) | 89,0 % (712/800) | 90,5 % (724/800) |
| CRUXEval-I /800 | 61,4 % (491/800) | 67,8 % (542/800) | 67,2 % (538/800) |
| Basic Security /95 | 70,5 % (67/95) | 78,9 % (75/95) | 84,2 % (80/95) |
| Panel /60 | 99,4 % ± 1,0 pp | 97,2 % (58,33/60) | 94,4 % (56,67/60) |
| Multi-IF /50 (loose/strict) | 66 / 62 | 56 / 54 | 54 / 52 |
| MultiChallenge /266 (strict) | 55,6 % (148/266) | 46,2 % (123/266) | 44,0 % (117/266) |
| Repo /50 (variantes de plantilla) | 20,0 % (10/50) | 70,0 % (35/50) | 70,7 % (35,33/50) |

Notas de la model card: Coding, Panel, HumanEval+, Multi-IF, IFBench_test y MultiChallenge tienen cero solapamiento con los datos de entrenamiento (auditorias exacta y de 13-gramas). Repo/50 son variantes de plantilla retenidas. MultiChallenge se puntua en modo estricto (respuesta vacia cuenta como fallo); la tasa de corte es del 15,35 % en el champion frente al 8,27 % del base. El modelo empeora respecto al base en Panel, Multi-IF y MultiChallenge.

## Requisitos de hardware

- VRAM estimada: con 26,4 mil millones de parametros en 8 bits, el peso ronda los 26-27 GB; en BF16 completo serian unos 53 GB. La inferencia requiere margen adicional para KV cache y activaciones.
- GPU recomendadas: el champion se entreno en B200; la reproduccion se hizo en RTX PRO 6000. Para inferencia, A100 80 GB o H100 son opciones holgadas; una RTX 4090 (24 GB) queda justa para 8 bits y probablemente requiera cuantizacion adicional o descarga por capas.
- Cabe en GPU de consumo: con cuantizacion de 8 bits, una RTX 4090 de 24 GB puede no ser suficiente para el modelo completo; seria necesario 4 bits o particionado.
- Opciones de despliegue: transformers (libreria declarada), con posible uso de vLLM o TGI para servir; llama.cpp/Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling2-v2b-merged (este) | 26,4 mil millones | no disponible | Apache 2.0 | Ajuste LoRA de competicion sobre Inkling-2-Mini; 528 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Modelo base sin ajuste; referencia de los benchmarks Stock |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | No se dispone de informacion de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El ajuste se limita a 120 claves de atencion; no modifica los expertos MoE ni la torre de vision, por lo que las mejoras se concentran en tareas de texto y codigo.
- El conjunto de entrenamiento es muy pequeno (576 filas), lo que aumenta el riesgo de sobreajuste a las plantillas de tarea; la suite Repo/50 usa variantes de plantilla retenidas, no tareas completamente nuevas.
- Empeora respecto al base en varias suites: Panel (97,2 % frente a 99,4 %), Multi-IF (56/54 frente a 66/62) y MultiChallenge (46,2 % frente a 55,6 %), con mayor tasa de corte en MultiChallenge (15,35 % frente a 8,27 %).
- Riesgo de alucinacion y sesgos: no documentado en la model card.
- Idiomas soportados: no disponibles; no hay garantia de rendimiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los expertos cuantizados pueden tener condiciones propias no detalladas.
- Es un artefacto de competicion con 0 likes y 528 descargas; no hay evidencia de validacion en produccion.
- La cuantizacion NVFP4/MXFP8 de los expertos puede requerir hardware compatible (B200, RTX PRO 6000) para un rendimiento optimo.

## Enlaces

- Hugging Face: https://huggingface.co/ayushchinmay/inkling2-v2b-merged
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/ayushchinmay/inkling2-v2b-sft-data
- Reproduccion de la receta: https://huggingface.co/ayushchinmay/inkling2-v2b-repro
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor: https://github.com/ayushchinmay

# AIQResearch/titan-nano-appsec-3b-GGUF

## Resumen
Titan Nano AppSec 3B es un modelo de generacion de texto especializado en seguridad de aplicaciones (AppSec), codificacion segura y soporte a operaciones de seguridad (SOC) con capacidad de tool calling. Lo desarrolla AIQResearch y se construye sobre Qwen2.5-Coder-3B-Instruct, con licencia Apache 2.0. Esta ficha corresponde concretamente a la variante cuantizada en GGUF (`AIQResearch/titan-nano-appsec-3b-GGUF`), pensada para ejecutarse con llama.cpp, Ollama y LM Studio, incluso en portatiles sin GPU.

El modelo base tiene 3.085.938.688 parametros y el repositorio GGUF ocupa 7,8 GB, repartidos en tres cuantizaciones: Q4_K_M (unos 1,80 GB), Q6_K (unos 2,36 GB) y Q8_0 (unos 3,06 GB). Su propuesta de valor no es una mejora general del rendimiento respecto a los modelos de 3B de referencia, sino un ajuste muy marcado hacia tareas de ciberseguridad: en el benchmark propio del autor con prompt neutro y sin herramientas obtiene 14/15 frente a 5/15 de Qwen2.5-Coder-3B, y en la suite agéntica con herramientas vinculadas alcanza 24/30 frente a 8/30. Solo se declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-Coder-3B-Instruct; detalles de capas y atencion no disponibles) |
| Parametros totales | 3.085.938.688 (3,1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no confirmada en la informacion disponible; el ejemplo oficial de llama.cpp usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los pesos de origen en BF16 estan en `AIQResearch/titan-nano-appsec-3b`) |
| Modelo base | AIQResearch/titan-nano-appsec-3b |
| Plantilla de chat | ChatML embebida en el GGUF |
| Tamano del repositorio | 7,8 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen2.5-Coder-3B-Instruct, un transformer decodificador de 3B parametros. La model card no documenta configuracion detallada de capas, cabezas de atencion ni tipo de atencion, por lo que este dato figura como no disponible. El modelo se presenta como un ajuste (fine-tuning) del base Qwen2.5-Coder para tareas de AppSec, SOC y codificacion segura, con soporte de tool calling y de etiquetas de referencia a MITRE ATT&CK, CWE y OWASP.

En cuanto al entrenamiento, esta ficha GGUF no publica receta de datos: no hay datos disponibles sobre numero de tokens, composicion del dataset, cantidades de SFT, RLHF o DPO. La model card remite a la ficha del modelo base (`AIQResearch/titan-nano-appsec-3b`) para la receta de entrenamiento completa y los desgloses por categoria. Las cuantizaciones GGUF se generan a partir de los pesos BF16 del modelo base y la plantilla ChatML se incluye embebida, de modo que Ollama y LM Studio seleccionan automaticamente la configuracion de chat.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla ChatML.
- Conocimiento de seguridad de aplicaciones: categorias CWE, controles OWASP y tecnicas MITRE ATT&CK.
- Codificacion segura: analisis y redaccion de codigo orientada a evitar vulnerabilidades.
- Tool calling y function calling, con cumplimiento de esquemas JSON y capacidad de abstenerse cuando no hay informacion suficiente.
- Flujos agénticos de varios pasos con herramientas vinculadas (alineacion con SOC y automatizacion de analisis).
- Despliegue en CPU, GPU de consumo y portatiles mediante llama.cpp, Ollama y LM Studio.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Triaje asistido en SOC: el modelo interpreta alertas y las enumera frente a CWE, OWASP o MITRE ATT&CK, y devuelve el resultado con un esquema JSON; es adecuado porque el ajuste se ha evaluado precisamente en tareas de CWE, OWASP y MITRE encadenadas a herramientas.
- Revision de codigo en pipelines de integracion continua: se puede invocar como paso de pre-merge para detectar patrones vulnerables en el diff, gracias a que el tool calling con esquema estricto se valida en el benchmark agéntico del autor (5/5 en esquema).
- Asistente de codificacion segura en IDE: completado y explicacion de fragmentos con recomendaciones de remediacion, ejecutando en local con Q4_K_M (unos 1,80 GB) o Q6_K (2,36 GB) sin necesidad de GPU dedicada.
- Generacion de consultas y reglas para escaneo de seguridad: el modelo puede producir comandos o reglas parametrizadas mediante function calling con argumentos tipados, lo que encaja con su capacidad de abstenerse cuando faltan datos.
- Explicacion de vulnerabilidades a equipos de desarrollo: a partir de un hallazgo concreto, el modelo redacta una explicacion tecnica fundamentada en CWE y la medida de mitigacion correspondiente, util en entornos con requisitos de confidencialidad donde no se puede enviar codigo a un servicio en la nube.
- Uso en portatil para analistas de seguridad en desplazamientos: la cuantizacion Q4_K_M (~2,4 GB de RAM) permite inferencia CPU en un portatil estandar con Ollama.

## Benchmarks y rendimiento
Los unicos resultados publicados corresponden a los pesos BF16 del modelo base declarados por el autor. No son mediciones de las cuantizaciones GGUF.

| Benchmark | Qwen2.5-Coder-3B | Llama-3.2-3B | Phi-4-mini (3,8B) | Titan-Nano-AppSec-3B (3,1B) |
|---|---|---|---|---|
| MMLU `computer_security` (0-shot, n=100) | 76,0 % | 68,0 % | 79,0 % | 73,0 % |
| Neutral-Prompt Security (sin herramientas, n=15) | 5/15 (33,3 %) | 4/15 (26,7 %) | 6/15 (40,0 %) | 14/15 (93,3 %) (5/5 CWE, 5/5 OWASP, 4/5 MITRE) |
| Agentic Security Suite (herramientas vinculadas, n=30) | 8/30 (26,7 %) | 4/30 (13,3 %) | 7/30 (23,3 %) | 24/30 (80,0 %) (5/5 esquema, 5/5 abstencion, 5/5 OWASP) |

Interpretacion: en rendimiento general de seguridad informatica (MMLU `computer_security`) el modelo queda por detras de Qwen2.5-Coder-3B y de Phi-4-mini, pero es claramente superior en las pruebas especificas del dominio y en el uso agéntico. No se han publicado datos de latencia ni de throughput.

## Requisitos de hardware
- Q4_K_M: archivo de unos 1,80 GB y unos 2,4 GB de RAM o VRAM estimados por el autor. Opcion por defecto para portatiles y CPU; cabe con holgura en GPUs de 4 GB o mas.
- Q6_K: archivo de unos 2,36 GB y unos 3,0 GB de RAM o VRAM estimados; conserva casi intacta la calidad en codigo y tool calling JSON.
- Q8_0: archivo de unos 3,06 GB y unos 3,8 GB de RAM o VRAM estimados; fidelidad cercana a BF16.
- GPUs recomendadas: el autor no publica recomendaciones formales. Por tamano, cabe en GPUs de consumo como RTX 3060 8 GB, RTX 4060 y RTX 4090 sin problemas; no requiere A100 ni H100.
- Despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/AIQResearch/titan-nano-appsec-3b-GGUF:Q4_K_M`), LM Studio y cualquier servidor compatible con GGUF. El ejemplo de llama.cpp fija `-c 8192`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU computer_security | Suite agéntica (autor) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Titan-Nano-AppSec-3B (Qwen2.5-Coder-3B base) | 3,1B | no disponible | 73,0 % | 24/30 | Apache 2.0 | GGUF, BF16 |
| Qwen2.5-Coder-3B-Instruct | 3,1B | no disponible | 76,0 % | 8/30 | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-3B-Instruct | 3,2B | no disponible | 68,0 % | 4/30 | licencia comunitaria Llama 3.2 | safetensors, GGUF |
| Phi-4-mini | 3,8B | no disponible | 79,0 % | 7/30 | MIT | safetensors, GGUF |

La ventaja de Titan-Nano-AppSec-3B no es el rendimiento general, donde Phi-4-mini y Qwen2.5-Coder-3B son iguales o mejores, sino sus resultados en las pruebas especificas de seguridad con y sin herramientas. Los datos de los tres modelos comparables provienen del mismo benchmark del autor, no de evaluaciones independientes.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor no publica analisis de sesgos.
- Riesgo de alucinacion: presente como en cualquier modelo de 3B; sus resultados propios muestran 4/5 en la categoria MITRE sin herramientas, lo que implica fallos ocasionales en la clasificacion.
- Idioma: solo ingles declarado. No hay garantia de calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto real no esta confirmada en la informacion disponible; el ejemplo oficial de llama.cpp usa 8192, por lo que conviene verificar el valor en la ficha del modelo base.
- Licencia: Apache 2.0, permite uso comercial con atribucion y redistribucion; conviene revisar tambien los terminos del modelo base Qwen2.5-Coder-3B-Instruct.
- Cuantizacion: los benchmarks publicados se midieron sobre BF16; Q4_K_M y Q6_K pueden degradar ligeramente el cumplimiento de esquemas JSON y la precision en tareas del dominio.
- Advertencia operativa: un modelo de 3B no debe usarse como unico mecanismo de decision en revisiones de seguridad o triaje SOC sin validacion humana.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa y de casos de uso contrastados.

## Enlaces
- Repositorio GGUF: https://huggingface.co/AIQResearch/titan-nano-appsec-3b-GGUF
- Modelo base: https://huggingface.co/AIQResearch/titan-nano-appsec-3b
- Demo en Space: https://huggingface.co/spaces/AIQResearch/titan-nano-appsec-3b
- Modelo de partida: Qwen2.5-Coder-3B-Instruct (no se proporciona enlace directo en la informacion disponible)

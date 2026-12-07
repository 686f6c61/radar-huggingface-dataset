# hardik-dwivedi/qwen2.5-1.5b-when2call-dpo

## Resumen

El modelo `hardik-dwivedi/qwen2.5-1.5b-when2call-dpo` es un adaptador LoRA (PEFT) entrenado mediante DPO (Direct Preference Optimization) sobre una variante fusionada del modelo Qwen2.5 de 1.500 millones de parametros, identificada como `hardik-dwivedi/qwen2.5-1.5b-when2call-dpo-merged`. Lo desarrolla el usuario hardik-dwivedi y su proposito, a juzgar por el nombre "when2call", parece orientado a ensenar al modelo a decidir cuando invocar herramientas o funciones (tool calling), si bien la model card no documenta explicitamente esta intencion.

Se trata de un adaptador de bajo rango (LoRA) distribuido en formato PEFT/safetensors, con un tamano de repositorio de 0,5 GB, lo que es coherente con pesos de adaptador mas los del modelo base fusionado. La libreria declarada es PEFT 0.21.3 y las etiquetas confirman el uso de TRL y Transformers para el entrenamiento con DPO.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: la model card esta practicamente vacia (todos los campos marcados como "More Information Needed"), no se declara licencia, no se especifican idiomas ni datos de entrenamiento, y el modelo acumula solo 56 descargas y 0 likes. Es, por tanto, un experimento de ajuste fino personal mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B); adaptador LoRA sobre modelo fusionado |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B); tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT 0.21.3, Transformers, TRL |
| Metodo de ajuste | DPO (Direct Preference Optimization) con LoRA |
| Modelo base | hardik-dwivedi/qwen2.5-1.5b-when2call-dpo-merged |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-1.5B, un transformer decoder-only con atencion causal estandar, mecanismo RoPE y normalizacion RMSNorm, aunque la model card no incluye detalles tecnicos del base. Sobre ese modelo se aplico un ajuste fino con LoRA (adaptadores de bajo rango) y posteriormente una fase de DPO, segun las etiquetas `lora`, `dpo` y `trl`. El resultado se publica como adaptador PEFT que referencia un checkpoint ya fusionado (`...-dpo-merged`), lo que sugiere un flujo de trabajo de entrenamiento del adaptador y posterior merge de pesos.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset de preferencias, los hiperparametros (rango LoRA, alpha, tasa de aprendizaje, numero de pasos) ni el regimen de precision (fp16/bf16). Tampoco se documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El unico dato verificable de infraestructura es la version de PEFT empleada (0.21.3).

## Capacidades

- Generacion de texto autoregresiva, heredada del base Qwen2.5-1.5B.
- Razonamiento basico y respuesta a instrucciones, presumiblemente reforzado por la fase DPO, aunque sin evaluacion publicada.
- Posible especializacion en decision de invocacion de herramientas (tool calling) por el nombre "when2call", pero no documentada ni verificada.
- Soporte multilingue: no disponible (el base Qwen2.5 cubre varios idiomas, pero no se confirma para este ajuste).
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades de vision o audio: no disponibles (el base es solo texto).
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Prototipado de enrutamiento de llamadas a herramientas: si la intencion "when2call" se confirma, el adaptador podria usarse para decidir en un pipeline si un turno de usuario requiere invocar una funcion externa; requiere validacion empirica previa.
- Experimentacion academica con DPO: util como ejemplo reproducible de ajuste por preferencias sobre un modelo pequeno con TRL y PEFT en entornos con recursos limitados.
- Generacion de texto ligera en local: al partir de un modelo de 1.500 millones de parametros, puede ejecutarse en GPU de consumo para tareas de redaccion sencilla o clasificacion generativa.
- Base para nuevos ajustes: sirve como punto de partida (adaptador LoRA) para experimentos de fine-tuning adicionales sobre Qwen2.5-1.5B.
- Evaluacion comparativa de tecnicas de alineacion: util en estudios que comparen DPO frente a SFT u otras tecnicas sobre modelos de menos de 2.000 millones de parametros.
- Docencia y demostraciones: por su tamano reducido y su naturaleza de adaptador, es adecuado para ilustrar el ciclo completo de entrenamiento con preferencias y publicacion en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en fp16 para el modelo base de 1.500 millones de parametros; alrededor de 1-2 GB con cuantizacion de 4 bits (el adaptador anade una sobrecarga minima, no cuantificada en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoria de casos sobredimensionadas.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: Transformers con PEFT (carga del adaptador sobre el base fusionado), llama.cpp u Ollama solo si se generan pesos GGUF (no publicados), vLLM y TGI para serving (requieren conversion y no se documenta compatibilidad).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hardik-dwivedi/qwen2.5-1.5b-when2call-dpo | 1.500 M (base) + adaptador LoRA | no disponible | no disponible | 56 descargas, 0 likes | Adaptador DPO experimental, model card vacia |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (segun documentacion oficial del base) | Apache 2.0 (segun el base oficial) | Ampliamente distribuido | Modelo oficial alineado por instrucciones, con benchmarks publicados |
| Qwen/Qwen2.5-1.5B | 1.500 M | 32.768 tokens (segun documentacion oficial del base) | Apache 2.0 (segun el base oficial) | Ampliamente distribuido | Modelo base sin alineacion |
| Meta-Llama-3.2-1B-Instruct | 1.240 M | 131.072 tokens (segun documentacion oficial) | Llama 3.2 Community License | Ampliamente distribuido | Alternativa de tamano similar con contexto mayor |

Nota: los datos de los modelos comparativos provienen de su documentacion oficial y no de la informacion proporcionada para este adaptador; se incluyen como referencia de categoria.

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan datos de entrenamiento, hiperparametros ni evaluacion, lo que impide reproducir o auditar el ajuste.
- Licencia no declarada: no se puede confirmar el uso comercial; ademas, la licencia del modelo base Qwen2.5 debe verificarse por separado antes de cualquier despliegue.
- Idiomas no declarados: se desconoce si el ajuste DPO degrada el multilingueismo del base.
- Riesgo de alucinacion: inherente a modelos de 1.500 millones de parametros y no mitigado de forma documentada.
- Sesgos: no evaluados ni documentados; se heredan los del base y los del dataset de preferencias, desconocido.
- Especializacion incierta: el nombre "when2call" sugiere una funcion concreta (decision de invocacion de herramientas) que no esta verificada ni evaluada.
- Madurez baja: 56 descargas, 0 likes y creado en noviembre de 2026 segun metadatos; no hay evidencia de uso en produccion.
- Sin garantias de calidad: al ser un experimento personal, no debe emplearse en entornos criticos sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/hardik-dwivedi/qwen2.5-1.5b-when2call-dpo
- Modelo base referenciado: https://huggingface.co/hardik-dwivedi/qwen2.5-1.5b-when2call-dpo-merged
- Paper de DPO (referencia metodologica): https://arxiv.org/abs/2305.18290
- Paper de LoRA (referencia metodologica): https://arxiv.org/abs/2106.09685
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700

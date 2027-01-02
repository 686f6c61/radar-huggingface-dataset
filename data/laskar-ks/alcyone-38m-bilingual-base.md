# laskar-ks/Alcyone-38M-bilingual-base

## Resumen

Alcyone-38M-bilingual-base es un modelo de generacion de texto publicado por el usuario laskar-ks en Hugging Face, con arquitectura GPT-2 (clase `GPT2LMHeadModel` de la libreria `transformers`) y 38.032.384 parametros totales segun los metadatos del Hub. El nombre sugiere un modelo base bilingue de tipo decoder-only, pero la model card no documenta la identidad de los idiomas entrenados ni datos de entrenamiento.

El modelo se distribuye en formato `safetensors` dentro de un repositorio de 0,5 GB y esta etiquetado para text-generation y text-generation-inference. Por su tamano (38M parametros) se situa en la categoria de modelos pequenos ligeros de GPT-2, un rango adecuado para experimentacion, fine-tuning barato y despliegue en CPU o GPU de consumo.

La relevancia de la ficha es limitada por falta de documentacion publica: la model card es la plantilla automatica de Hugging Face sin rellenar, no hay licencia declarada, no hay descripciones de datos de entrenamiento ni resultados de evaluacion, y las descargas y likes son cero en la fecha de consulta. Cualquier uso en produccion requiere validacion propia del comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (decoder-only transformer, clase `gpt2` de `transformers`) |
| Parametros totales | 38.032.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre indica "bilingual", pero no se especifican los idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags del Hub es `gpt2`, es decir, un transformer decoder-only con atencion causal, del que no se conocen detalles de profundidad, numero de cabezas, dimension oculta ni tamano de vocabulario. El numero de parametros (38,03 millones) es coherente con una configuracion GPT-2 pequena, pero no hay informacion en la model card sobre las hiperparametros concretos.

Tampoco hay informacion sobre el entrenamiento: no se indica el numero de tokens, la composicion del dataset, si se aplico ajuste por instrucciones (SFT/RLHF/DPO) ni tecnicas de optimizacion. La model card es la plantilla generada automaticamente por Hugging Face, con todos los campos marcados como "[More Information Needed]". El unico enlace tecnico presente es el del paper de Lacoste et al. (2019) sobre estimacion de emisiones, que es una referencia de la plantilla y no documenta el entrenamiento del modelo.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Soporte en la libreria `transformers` para carga directa y uso con `AutoModelForCausalLM`.
- Compatible con endpoints de inferencia de Hugging Face (`endpoints_compatible`) y con `text-generation-inference` segun los tags.
- Capacidades de razonamiento, codigo, matematicas, vision, audio o tool calling: no disponibles o no documentadas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no verificables; el nombre indica "bilingual" pero no se lista ningun idioma.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Experimentacion academica con modelos GPT-2 pequenos: el modelo sirve como base para estudiar dinámica de entrenamiento, tecnicas de fine-tuning o investigación comparativa, dado su tamano reducido y su interoperabilidad con `transformers`.
- Fine-tuning ligero en tareas de dominio: con 38M parametros, el ajuste completo o con LoRA cabe en una GPU de consumo; se puede adaptar a clasificacion o generacion de texto corto en un dominio especifico (por ejemplo, titulares o mensajes cortos).
- Prototipado de pipelines de generacion: util para validar integraciones con `text-generation-inference` o endpoints de Hugging Face antes de migrar a modelos mayores, ya que el coste de inferencia es minimo.
- Pruebas de cuantizacion y despliegue en CPU: al ser tan pequeno, permite validar herramientas de conversion y cuantizacion (ONNX, int8) sin recursos significativos.
- Generacion de texto en entornos con restricciones de memoria: el repo de 0,5 GB y sus 38M parametros hacen viable la inferencia en dispositivos de borde (Raspberry Pi, moviles) si la licencia lo permite.
- Educacion y demostraciones: ejemplo autocontenido para explicar la arquitectura GPT-2 y el flujo de carga de modelos en `transformers`, aunque el comportamiento real del modelo no esta evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 152 MB solo para pesos (38M x 4 bytes), mas overhead de activaciones y KV cache.
- En fp16/bf16: cerca de 76 MB para pesos, mas el resto de memoria de inferencia.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, incluso integradas) y es ejecutable en CPU.
- GPU recomendadas: no hay requisitos especificos; cualquier GPU con mas de 1 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` (nativo), `text-generation-inference` (segun tags), vLLM y llama.cpp/Ollama no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Alcyone-38M-bilingual-base | 38,03M | no disponible | no disponible | Hugging Face (laskar-ks) |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT | Hugging Face / OpenAI |
| DistilGPT-2 | 82M | 1024 tokens | Apache 2.0 | Hugging Face |
| GPT-2 medium | 355M | 1024 tokens | MIT | Hugging Face |

La comparativa se limita a modelos GPT-2 de referencia; no hay datos de rendimiento del modelo evaluado que permitan comparar calidad, y la falta de licencia declarada impide valorar su idoneidad frente a las alternativas con licencias permisivas.

## Limitaciones y advertencias

- La model card es la plantilla automatica sin rellenar: no hay informacion sobre datos de entrenamiento, idiomas, sesgos, evaluacion ni uso previsto.
- No hay licencia declarada, por lo que el uso comercial y la redistribucion no estan autorizados de forma explicita.
- Sin datos de evaluacion, no puede asumirse ninguna capacidad de razonamiento, codigo o matemáticas; el riesgo de alucinacion y de texto incoherente es alto en un modelo de 38M parametros entrenado sin documentacion.
- La longitud de contexto no esta especificada; usar mas de la ventana nativa de GPT-2 sin verificar puede degradar la generacion.
- El nombre indica "bilingual", pero no se especifican los idiomas; no se puede asumir un buen rendimiento en castellano.
- El modelo no parece haber sido revisado por la comunidad (0 descargas, 0 likes en la fecha de consulta), lo que aumenta el riesgo de pesos corruptos o configuraciones inconsistentes.
- En produccion, cualquier uso debe ir precedido de una evaluacion propia y de una verificacion de la procedencia y licencia de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laskar-ks/Alcyone-38M-bilingual-base
- Paper de referencia de la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de ML: https://mlco2.github.io/impact

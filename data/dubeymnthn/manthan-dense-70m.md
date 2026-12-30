# dubeymnthn/manthan-dense-70m

## Resumen

manthan-dense-70m es un modelo de lenguaje decoder-only de tipo dense, con 73.421.568 parametros, desarrollado por el usuario dubeymnthn y publicado en Hugging Face. Se presenta como un modelo pequeno entrenado desde cero sobre texto en ingles, hindi, sanscrito y hinglish, lo que lo orienta a experimentacion en idiomas indoarios y a entornos de recursos limitados.

El modelo resuelve el problema de disponer de una base lingueistica compacta y entrenada de forma especifica para ingles, hindi y sanscrito, con soporte de texto mezclado tipo hinglish. Es relevante ahora por su caracter reproducible y ligero: 2.000 millones de tokens de entrenamiento, 7.629 pasos y un tamano de repositorio de 0,3 GB lo convierten en una opcion viable para pruebas academicas y para experimentar con una arquitectura propia fuera del ecosistema estandar de Transformers.

La arquitectura es una implementacion personalizada, cargada mediante el script `manthan_moe.py` y no mediante `transformers.AutoModel`. Aunque el nombre del archivo sugiere componente MoE, la ficha del modelo y los metadatos lo describen como denso, con 73,4 millones de parametros totales y sin parametros activos diferenciados. No se ha publicado informacion sobre ventana de contexto maxima, cuantizaciones soportadas ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only dense, implementacion personalizada (`ManthanLM`) |
| Parametros totales | 73.421.568 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, hindi, sanscrito, hinglish |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), mas `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un decoder de arquitectura personalizada. Los metadatos del Hub incluyen el tag `manthan`, y la model card indica explicitamente que debe cargarse con la clase `ManthanLM` definida en `manthan_moe.py`, pasando una configuracion leida desde `config.json`. No se documentan detalles internos como el tipo de atencion, el numero de capas, la dimension oculta, el tipo de normalizacion ni el esquema de позиciones.

El entrenamiento se realizo desde cero sobre 2,00B tokens y 7.629 pasos, con una perdida media de validacion de 2,9644. La composicion exacta del dataset no esta disponible, aunque la model card confirma que se combino texto en ingles, hindi, sanscrito y hinglish. Tampoco se documenta el uso de RLHF, DPO, instruccion tuning o tecnicas como decodificacion especulativa. El tokenizador se distribuye como `tokenizer.json` en formato compatible con la libreria `tokenizers`.

## Capacidades

- Generacion de texto autorregresiva en ingles, hindi, sanscrito e hinglish.
- Modelado de texto mezclado ingles-hindi (hinglish), util para contenido informal y redes sociales.
- Generacion de texto en sanscrito, un idioma con poca cobertura en modelos pequenos.
- Inferencia en CPU o GPU de gama baja por su tamano reducido (aproximadamente 70 millones de parametros).
- Carga manual desde safetensors sin depender de `transformers.AutoModel`, lo que facilita su inspeccion y modificacion.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento o etiquetas think: no documentado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Experimentacion academica con arquitecturas custom: permite estudiar el comportamiento de un decoder propio a escala de 70M entrenado en 2B tokens sin requerir infraestructura grande.
- Prototipos de generacion de texto en hindi o hinglish: puede emplearse para generar respuestas cortas o completar frases en escenarios informales, dado que fue entrenado especificamente con esos idiomas.
- Generacion y exploracion de contenido en sanscrito: uso en proyectos culturales o lingueisticos que necesiten completar o generar texto en este idioma con un modelo ligero.
- Pruebas de integracion en pipelines de investigación: al cargarse desde `manthan_moe.py` con safetensors, es adecuado para validar flujos de carga, tokenizacion y generacion sin usar Transformers.
- Ajuste fino experimental en datasets indoarios: su tamano reducido permite fine-tuning completo o LoRA en una sola GPU de consumo, aunque la licencia no esta aclarada.
- Inferencia local en entornos con poco presupuesto de VRAM: con ~73M parametros en FP16 ocupa aproximadamente 150 MB, viable en CPU, portatiles y GPUs basicas.
- Educacion y demostraciones de LLMs: util para ensenar el ciclo completo de entrenamiento e inferencia de un modelo decoder desde cero.
- Evaluacion de vitalidad idiomatica: puede servir como baseline para comparar perdidas y perplejidad en hindi, hinglish y sanscrito frente a otros modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta la perdida media de validacion (2,9644), el numero de pasos (7.629) y el numero de tokens entrenados (2,00B), sin comparaciones con MMLU, HumanEval, GSM8K ni otras pruebas estandar.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 147 MB solo para pesos (73,4M × 2 bytes), mas estado de inferencia y memoria del tokenizador; cabe holgadamente en cualquier GPU de consumo.
- VRAM estimada en FP32: aproximadamente 294 MB para pesos.
- Cabe en GPU de consumo como RTX 3050, RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas.
- Funciona en CPU: al ser un modelo de ~70M, la generacion es viable en CPU, aunque la latencia dependera del hardware y de la longitud de generacion.
- Opciones de despliegue: no es compatible con `transformers.AutoModel`, por lo que vLLM, TGI u Ollama no funcionan de forma estandar. El despliegue requiere cargar manualmente `model.safetensors` con `safetensors.torch.load_file` y la clase `ManthanLM` del script incluido. La conversion a GGUF/llama.cpp no esta soportada de fabrica y requeriria implementar la arquitectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Carga estandar |
|---|---|---|---|---|---|
| manthan-dense-70m | 73,4M | no disponible | en, hi, sa, hinglish | no disponible | No (script custom) |
| TinyStories / TinyLLM ~70M (referencia generica) | ~70M | no disponible | mayoritariamente en | variable | Si (transformers) |
| GPT-2 small | 124M | 1.024 tokens | en | MIT | Si (transformers) |
| DistilGPT-2 | 82M | 1.024 tokens | en | MIT | Si (transformers) |

El modelo se posiciona por debajo de GPT-2 small en numero de parametros (73,4M frente a 124M) y similar a DistilGPT-2 (82M), pero a diferencia de estos anade cobertura de hindi, sanscrito y hinglish. Su principal diferencial negativo es la falta de compatibilidad con el ecosistema Transformers, la licencia no declarada y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Licencia no disponible: no se declara si se permite uso comercial, modificacion o redistribucion; no debe usarse en produccion sin aclaracion del autor.
- Arquitectura personalizada: no es compatible con `transformers.AutoModel`, vLLM, TGI, Ollama ni llama.cpp de forma estandar; el script `manthan_moe.py` debe incluirse en el entorno y adaptarse.
- Sin benchmarks: no hay evidencia publicada de calidad en tareas estandar; el modelo probablemente tiene un rendimiento limitado por su escala (70M) y por el volumen de entrenamiento (2B tokens).
- Riesgo de alucinacion: alto en un modelo de este tamano entrenado con 2B tokens, especialmente en idiomas de baja representacion como el sanscrito.
- Ventana de contexto no documentada; no se debe asumir un contexto largo.
- Idiomas: la model card no detalla el equilibrio de la mezcla; el sanscrito y el hinglish pueden tener cobertura desigual.
- No se documenta alineacion (RLHF, DPO o instruccion tuning), por lo que no es un modelo de chat fiable.
- El nombre del archivo `manthan_moe.py` junto con la descripcion de modelo denso genera ambiguedad sobre si existe una variante MoE; conviene revisar el codigo antes de usar.
- No se ha publicado informacion sobre tokenizador, preprocesado, sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dubeymnthn/manthan-dense-70m
- Repositorio de la arquitectura: incluido en el propio repositorio como `manthan_moe.py` (no se ha encontrado enlace externo)
- Paper, blog o demo: no disponibles

# baibai007/qingyi-0.5b

## Resumen
QingYi 0.5B es un modelo de traduccion bidireccional ingles-chino obtenido por ajuste fino con LoRA del modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario baibai007 en Hugging Face. Su proposito es la traduccion especializada de documentacion tecnica y resumenes academicos, con prompts de sistema bloqueados que fuerzan la preservacion literal de Markdown, codigo, parametros, rutas y formulas.

Se distribuye como peso BF16 fusionado sin perdida (cargable directamente con `transformers`) y como paquete cuantizado INT8 para MNN orientado a inferencia offline en Android. Por su tamano reducido (0,5B parametros) y su licencia Apache 2.0, es relevante para despliegues en dispositivos de borde (edge AI) donde no se quiere depender de servicios en la nube.

El repositorio ocupa aproximadamente 1,5 GB e incluye tambien el paquete MNN INT8 (unos 505,57 MB descomprimido) para la aplicacion Android "轻译". La model card remite al repositorio GitHub del autor para el APK, el codigo fuente y los scripts de limpieza de datos y evaluacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (familia Qwen2, base Qwen2.5-0.5B-Instruct) |
| Parametros totales | No disponible (el alcance del recuento de parametros del repo no esta verificado; la denominacion comercial indica ~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-0.5B-Instruct; no indicada en la model card) |
| Tipos de cuantizacion | BF16 (pesos fusionados sin perdida) e INT8 (paquete MNN para Android) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raiz, BF16); MNN (llm.mnn, llm.mnn.weight y tokenizer.mtok) para movil |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer autorregresivo de la familia Qwen2 con tokenizador propio. El autor aplica un ajuste fino con LoRA en BF16 sobre el modelo base y despues fusiona los adaptadores de forma sin perdida, generando un juego de pesos completo compatible con `AutoModelForCausalLM.from_pretrained`.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La especializacion en traduccion tecnica y academica se implementa mediante cuatro prompts de sistema bloqueados (`[tech_en2zh]`, `[tech_zh2en]`, `[acad_en2zh]`, `[acad_zh2en]`) que deben usarse con la plantilla ChatML estandar. Para el despliegue en movil se ofrece una exportacion INT8 a MNN, que permite inferencia offline en dispositivos Android arm64.

## Capacidades
- Traduccion bidireccional ingles-chino (en-zh y zh-en).
- Traduccion tecnica con preservacion estricta de Markdown, bloques de codigo, parametros de linea de comandos, rutas de ficheros y formulas.
- Traduccion de resumenes academicos manteniendo terminologia tecnica, cifras y formulas.
- Dependencia de plantilla ChatML y de los prompts de sistema bloqueados para el comportamiento esperado (cuatro modos: tecnico y academico, en ambas direcciones).
- Inferencia offline en Android mediante MNN INT8.
- Capacidades de generacion de texto heredadas del modelo base Qwen2.5-0.5B-Instruct (no documentadas como objetivo de este ajuste).
- Soporte de tool calling y agentes: no documentado en la model card; cualquier capacidad de este tipo procederia del modelo base y no esta validado tras el ajuste.

## Casos de uso
- Localizacion de documentacion tecnica: traducir READMEs, guias de API y manuales de en a zh (o viceversa) mediante el prompt `[tech_en2zh]` o `[tech_zh2en]`, manteniendo intactos los fragmentos de codigo y las rutas.
- Traduccion de resumenes de articulos cientificos: convertir abstracts en ingles a chino academico con `[acad_en2zh]`, preservando terminologia y formulas, para revisiones de literatura internas.
- Traduccion offline en movil: la app Android "轻译" usa el paquete MNN INT8 (unos 505 MB descomprimidos) para traducir sin conexion, util en entornos sin red como viajes o zonas con conectividad limitada.
- Pipelines de documentacion continua: integracion en CI para traducir automaticamente notas de version (changelogs) o guias nuevas al chino con validacion manual posterior, gracias a la carga directa de pesos safetensors con `transformers`.
- Generacion de subtitulos o documentacion bilingue: traducir parrafos de manuales y fichas de producto manteniendo el formato Markdown, de modo que el resultado se puede publicar sin reformateo.
- Prototipado de asistentes de traduccion de bajo coste: por su tamano (0,5B) y licencia Apache 2.0, sirve como componente base en entornos de desarrollo con recursos limitados, antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Los pesos BF16 de un modelo de ~0,5B ocupan en torno a 1 GB en memoria; el repositorio tiene 1,5 GB, coherente con los pesos y ficheros del paquete movil.
- La cuantizacion INT8 para MNN reduce el paquete a unos 505,57 MB descomprimidos, terreno de dispositivos ARM64 con Android.
- GPU recomendadas: no especificadas en la informacion disponible; un modelo de este tamano es ejecutable en GPU consumer (por ejemplo, RTX 3060, RTX 4090) y en CPU moderna, normalmente con holgura de VRAM.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained` (pesos safetensors), MNN en Android (paquete INT8), y conversion manual a GGUF, MLX u OpenVINO segun la propia model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QingYi 0.5B | ~0,5B (no verificado) | No disponible | Traduccion tecnica/academica en-zh, zh-en; movil offline | Apache 2.0 | Hugging Face + GitHub (APK) |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | No disponible en esta ficha | Modelo general de instrucciones | Apache 2.0 | Hugging Face |
| Modelos de traduccion en-zh de mayor tamano (p. ej. NLLB-200 / OPUS-MT) | No disponible | No disponible | Traduccion multilingue general | Varía (CC-BY / Apache) | Hugging Face |

La comparacion con modelos de traduccion dedicados de gran tamano no esta cuantificada con benchmarks en la informacion disponible; la ventaja declarada de QingYi es el despliegue local en movil con cuantizacion INT8 y prompts especializados para preservar formato tecnico.

## Limitaciones y advertencias
- Solo documenta soporte para ingles y chino; el comportamiento en otros idiomas no esta garantizado.
- Requiere los cuatro prompts de sistema bloqueados y la plantilla ChatML estandar; fuera de ellos no se garantiza la salida preservando Markdown, codigo o formulas.
- No hay benchmarks publicados que respalden la calidad de traduccion frente a modelos mayores.
- Errores de traduccion y alucinacion posibles, como en cualquier modelo de generacion; en dominios muy especializados conviene revision humana.
- El alcance del recuento de parametros del repositorio no esta verificado; la cifra ~0,5B proviene de la denominacion y del modelo base.
- Las capacidades de tool calling y agentes no estan documentadas tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-0.5B-Instruct y del codigo/app en el GitHub del autor.

## Enlaces
- Hugging Face: https://huggingface.co/baibai007/qingyi-0.5b
- Repositorio GitHub: https://github.com/l123z456k789-png/qingyi-translate
- Release v1.0.0 (APK Android): https://github.com/l123z456k789-png/qingyi-translate/releases/tag/v1.0.0
- Descarga directa del APK: https://github.com/l123z456k789-png/qingyi-translate/releases/download/v1.0.0/qingyi-arm64.apk
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paquete MNN INT8 dentro del repo: `mobile/qingyi-0.5b-mnn-int8.zip`
- Paper, blog o demo adicionales: no disponibles

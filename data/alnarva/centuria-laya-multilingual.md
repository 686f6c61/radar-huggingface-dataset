# alnarva/centuria-laya-multilingual

## Resumen

`alnarva/centuria-laya-multilingual` es un checkpoint de la familia Laya, un modelo de clasificación y enrutamiento de texto de tipo no autorregresivo ("System 1") desarrollado por alnarva a partir del encoder mmBERT-base. En lugar de generar texto, recibe un estado (texto, correo, ticket o JSON) y un conjunto de preguntas tipadas, y devuelve respuestas tipadas con probabilidades en un único forward pass, lo que elimina la necesidad de parsear salidas y reduce el riesgo de alucinación.

Con 321.908.998 parámetros y una ventana nativa de 1.024 tokens ampliable hasta 8.192, está pensado para cargas multilingües (más de 100 idiomas según la model card) donde el checkpoint en inglés de la familia se degrada. Su relevancia actual radica en su uso como capa de guardrails, moderación y enrutamiento en pipelines de producción, con licencia Apache 2.0 que permite uso comercial.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card pública; no se han encontrado resultados de benchmarks independientes ni documentación adicional fuera de esos materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base), no autorregresivo, orientado a clasificación |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens por defecto; hasta 8.192 con `max_len=8192` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe, más de 100 idiomas (en, de, fr, es, pt, it, nl, sv, da, nb, ru, pl, tr, ar, he, fa, ur, hi, bn, ta, te, kn, ml, th, vi, id, ms, tl, ja, ko, zh, el, hu, fi, ro, sq, sl, sw, af, cy, am, hy, ka, km, my, mn, lv, is, az, jv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea mmBERT-base como encoder y sigue el paradigma "System 1" de la familia Laya: en un solo paso hacia adelante evalúa preguntas tipadas (por ejemplo, tipo `choice` o `noul`) sobre un estado de entrada y devuelve respuestas con probabilidades calibradas. No genera texto libre, por lo que no hay salida que parsear ni contenido inventado. La model card menciona las etiquetas `calibrated-decisions` y `rlcd`, lo que sugiere un proceso de ajuste orientado a calibración de confianza y decisiones, aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Como innovación destacable, el modelo está diseñado para convivir con el checkpoint en inglés dentro de un `Router` que decide el idioma a partir del script del texto de entrada antes del forward pass. La model card advierte de que la confianza del modelo no sirve como señal de aviso cuando un checkpoint no puede leer su entrada: el checkpoint inglés mantiene confidencias de 0,89 a 0,96 incluso con precisión cercana a cero en idiomas como jemer, hebreo o armenio. Este checkpoint multilingüe corrige ese comportamiento.

## Capacidades

- Clasificación de texto multilingüe con preguntas tipadas y salida de probabilidades calibradas.
- Enrutamiento de peticiones por idioma o script mediante el componente `Router` de la librería `laya`.
- Soporte de decisiones de tipo elección múltiple (`choice`) y de sí/no o utilidad (`noul`).
- Procesamiento de estados estructurados: texto plano, correos, tickets y JSON.
- Ventana ampliable a 8.192 tokens para documentos largos (con precisión variable más allá de unos 4.000 tokens).
- Uso como capa de guardrails, moderación y clasificación de intenciones.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada ticket por departamento (facturación, técnico, ventas) en más de 100 idiomas con una sola pasada, lo que permite dirigir el ticket al equipo correcto sin generar texto intermedio.
- Moderación y guardrails en plataformas multilingües: se formulan preguntas tipadas sobre el contenido (por ejemplo, si solicita un reembolso o si contiene lenguaje abusivo) y se obtiene una respuesta con probabilidad calibrada para aplicar políticas automáticas.
- Clasificación de intenciones en asistentes conversacionales: con 20 opciones de intención, la model card reporta una precisión macro de 0,366 en las 51 lenguas de MASSIVE frente a 0,227 del checkpoint inglés, lo que lo hace adecuado para prefiltrar la intención antes de invocar un LLM generativo.
- Análisis de correos y formularios con acentos eliminados: la model card indica que recibe español, italiano, portugués y francés en ASCII plano (sin tildes) que llegan desde clientes de correo o sistemas de tickets, además de portugués de Brasil y texto romanizado en bengalí.
- Procesamiento de documentos largos: con `max_len=8192` puede analizar contratos, informes o hilos de correo de hasta unos 4.000 tokens con precisión estable (16 a 18 de 20 aciertos según la model card), útil para extraer decisiones estructuradas sin generar resúmenes.
- Enrutamiento previo a un LLM generativo en arquitecturas híbridas: el `Router` decide si la petición va al checkpoint inglés o al multilingüe antes de ejecutar el modelo, evitando cambios de checkpoint en cada cambio de idioma y reduciendo latencia en servidores con cargas mixtas.
- Clasificación de documentos JSON en pipelines de datos: al aceptar estados en JSON, puede etiquetar registros estructurados con preguntas tipadas en un único forward pass, sin necesidad de un modelo generativo.

## Benchmarks y rendimiento

La model card incluye resultados propios sobre clasificación de intenciones en las 51 lenguas de MASSIVE (20 opciones, azar = 0,050) y sobre XNLI en 15 lenguas. No se han publicado resultados independientes de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de clasificación.

| Benchmark | `laya` (inglés) | `laya-multilingual` |
|---|---|---|
| MASSIVE, precisión macro (51 lenguas) | 0,227 | 0,366 |
| MASSIVE, ECE macro | 0,733 | 0,387 |
| Lenguas que superan 3x el azar | 23 / 51 | 45 / 51 |
| XNLI inglés | 0,860 | 0,843 |
| XNLI otras 14 lenguas | No disponible | No disponible |

Ejemplos por lengua en MASSIVE (precisión): árabe 0,110 → 0,400; bengalí 0,080 → 0,290; azerí 0,100 → 0,300; hindi 0,100 → 0,387; coreano 0,110 → 0,490; turco 0,140 → 0,437. En documentos largos, la model card reporta 16 a 18 aciertos de 20 con hasta unos 4.000 tokens de contexto, y 8 a 17 de 20 más allá de esa longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 322 millones de parámetros en fp16 el peso ronda los 0,65 GB, y el repositorio ocupa 0,7 GB.
- GPU recomendadas: no disponible; la model card solo menciona una medición en GPU de Apple, con unos 1,7 s para una entrada de 4.000 tokens.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque no se especifican modelos concretos.
- Opciones de despliegue: librería `laya` (`pip install laya`), compatible con `transformers` y con endpoints del Hub (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible salvo el dato de 1,7 s por entrada de 4.000 tokens en GPU de Apple; la model card indica que el tiempo sigue la longitud real de la entrada, no el límite `max_len`.
- Nota de despliegue: si `laya.load()` se cuelga, ejecutar con `USE_TF=0` para evitar un deadlock de abseil cuando TensorFlow está instalado.

## Comparativa con modelos similares

| Modelo | Encoder | Parámetros | Contexto | Uso principal | Licencia |
|---|---|---|---|---|---|
| `alnarva/centuria-laya-multilingual` | mmBERT-base | 322M | 1.024 (hasta 8.192) | Más de 100 idiomas, ~2x más rápido | Apache 2.0 |
| `convaiinnovations/laya` | ModernBERT-large | 421M | 512 | Inglés | No disponible en la información |
| `convaiinnovations/laya-typed-decisions` | ModernBERT-large | 421M | 1.024 | Flujos de decisiones tipadas | No disponible en la información |

La comparativa se limita a los checkpoints de la propia familia Laya documentados en la model card; no se dispone de datos sobre alternativas de otros autores.

## Limitaciones y advertencias

- La precisión en lenguas de bajos recursos sigue siendo baja en términos absolutos: la media macro en MASSIVE es 0,366 sobre 20 opciones, y lenguas como bengalí (0,290) o azerí (0,300) quedan lejos de un uso sin supervisión.
- La precisión en documentos largos decae más allá de unos 4.000 tokens (8 a 17 aciertos de 20 frente a 16 a 18 de 20); la model card recomienda validar la precisión en datos propios.
- La ventana nativa es de 1.024 tokens; si no se pasa `max_len=8192`, los documentos largos se truncan.
- La confianza del modelo no sirve como señal de aviso cuando no puede leer la entrada: el checkpoint inglés mantiene confidencias de 0,89 a 0,96 con precisión cercana a cero, y el enrutamiento debe hacerse por script antes del forward pass.
- El modelo no genera texto ni razona en varios pasos; no es adecuado para tareas generativas, tool calling ni agentes.
- No se documentan sesgos específicos ni datos de composición del entrenamiento, por lo que no se puede evaluar el sesgo de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero no se detallan restricciones adicionales en la información disponible.
- Riesgo de alucinación: al no generar texto, el riesgo se reduce a errores de clasificación y a confianza mal calibrada, no a contenido inventado.
- La model card advierte de un posible cuelgue en `laya.load()` si TensorFlow está instalado; usar `USE_TF=0`.

## Enlaces

- Hugging Face: https://huggingface.co/alnarva/centuria-laya-multilingual
- Familia Laya: https://huggingface.co/convaiinnovations/laya
- Checkpoint en inglés: https://huggingface.co/convaiinnovations/laya
- Checkpoint de decisiones tipadas: https://huggingface.co/convaiinnovations/laya-typed-decisions
- Repositorio GitHub de Laya: https://github.com/NandhaKishorM/laya
- Gráfica de precisión en contexto largo: https://raw.githubusercontent.com/NandhaKishorM/laya/main/assets/long_context_8192.png

# JinDoe0/forecasting-loras

## Resumen

`JinDoe0/forecasting-loras` es un repositorio de agregación que reúne ocho adaptadores LoRA de terceros para la familia de modelos de series temporales Chronos-2, tanto en su variante completa (`amazon/chronos-2`) como en la pequeña (`autogluon/chronos-2-small`). El autor, JinDoe0, no entrena nada nuevo: empaqueta los pesos sin modificar de los publicadores originales en archivos ZIP, con un `adapter_config.json` reconstruido a partir de la configuración publicada y con algunos campos por defecto omitidos.

Los adaptadores cubren casos concretos de predicción: carga eléctrica diaria en la UE y en Polonia, cotización horaria del S&P 500 (ticker SPY) y bitcoin, entre otros. El repositorio existe para facilitar el descubrimiento y la descarga en lote de estos LoRA dispersos, pero el propio autor advierte de que no se han ejecutado pruebas de inferencia y de que hay que revisar la configuración original antes de usar en producción.

Es relevante por su transparencia: cada entrada tabula el publicador original, el modelo base, el tamaño de los pesos (entre 1,66 MB y 19,34 MB) y la licencia de cada adaptador, lo que permite auditar procedencia y términos antes de integrar cualquier LoRA en un pipeline de forecasting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelos base Chronos-2 (serie temporal); la arquitectura concreta de los LoRA no disponible |
| Parametros totales | No disponible (los pesos del adaptador oscilan entre 1,66 MB y 19,34 MB; los parametros del modelo base no se listan) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (se trata modelos de forecasting numérico, no de lenguaje) |
| Licencia | `other` para el repositorio; cada adaptador tiene su propia licencia: Apache-2.0 (siete) y MIT (uno) |
| Formato de pesos | Archivos ZIP con pesos LoRA y `adapter_config.json` reconstruido |

## Arquitectura y entrenamiento

El repositorio no define arquitectura propia: es un índice de adaptadores de bajo rango (LoRA) pensados para acoplarse a los modelos fundacionales de forecasting `amazon/chronos-2` y `autogluon/chronos-2-small`. Chronos-2 es una familia de modelos de series temporales basada en los papers originales de Chronos (procesamiento de series como tokens/discretización o representación continua, según la versión), pero la model card de este repositorio no detalla la arquitectura interna, el número de tokens de entrenamiento, la composición de los datasets ni si las publicaciones originales usaron RLHF/DPO (irrelevante por ser modelos numéricos).

Lo que sí aporta el repositorio son los datos de los adaptadores: ocho ZIP, uno por carpeta, cada uno con los pesos sin cambios del autor original. Se descomprime un archivo por directorio y se carga con el modelo base correspondiente. Los `adapter_config.json` fueron reconstruidos a partir de los ajustes publicados, con algunos campos por defecto omitidos, por lo que el autor recomienda verificar la configuración upstream antes de cualquier despliegue. No se han ejecutado pruebas de inferencia en ninguno de los adaptadores.

## Capacidades

- Predicción de series temporales (forecasting) mediante el modelo base Chronos-2, con adaptadores especializados por dominio.
- Carga eléctrica diaria (day-ahead) en contextos UE y Polonia.
- Predicción de carga eléctrica europea (`chronos2-lora-eu-load`).
- Predicción horaria de cripto (`chronos-2-lora-crypto-hourly`).
- Predicción horaria de un activo financiero estadounidense (`chronos-2-spy-1h-lora`).
- Adaptador genérico afinado de segunda versión (`chronos-2-fine-tuned-LoRA-v2`).
- Soporte de tool calling, agentes, capacidades multilingües y vision/audio: no aplicable ni disponible para este tipo de modelo.

## Casos de uso

- Predicción de carga eléctrica día adelante en mercados europeos: se carga el LoRA `chronos-2-lora-eu-day-ahead` sobre `amazon/chronos-2` para predecir la demanda horaria del día siguiente, aprovechando la especialización en datos de carga europeos.
- Estimación de carga para operador regional en Polonia: el adaptador `chronos-2-small-lora-pl-day-ahead` sobre `autogluon/chronos-2-small` permite ejecutar forecasting de bajo coste computacional sobre datos polacos.
- Predicción horaria de bitcoin: `chronos-2-lora-crypto-hourly` sobre `amazon/chronos-2` aplicado a series de precios/volumen de cripto en intervalos de una hora.
- Predicción horaria de SPY: `chronos-2-spy-1h-lora` sobre `amazon/chronos-2` para series horarias de índices ETFs cotizados en EE. UU.
- Optimización de despacho energético: los adaptadores de carga permiten predecir demanda para programar generación y reducir costes de desvío en mercados de electricidad.
- Investigación comparativa de LoRA en forecasting: al reunir varios adaptadores del mismo modelo base en un único repositorio, se simplifica la evaluación de cómo distintos datasets y publicadores influyen en el rendimiento del mismo backbone.
- Pipeline de experimentación en industrias con datos propios: servir como punto de partida para cargar un LoRA en un servidor de inferencia y validar contra los datos reales de la organización antes de decidir si se reentrena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio ni siquiera incluye pruebas de inferencia; no hay métricas de MAE, RMSE, MAPE ni comparativas con otros modelos de forecasting.

## Requisitos de hardware

- Los adaptadores LoRA son ligeros: entre 1,66 MB y 19,34 MB por archivo, por lo que caben con holgura en cualquier GPU consumer con unos pocos GB de VRAM, siempre que el modelo base quepa en memoria.
- El requisito real lo fija el modelo base (`amazon/chronos-2` o `autogluon/chronos-2-small`), cuyos pesos y tamaño no se especifican en la model card.
- El tamaño de 19,34 MB del LoRA de cripto horaria sugiere un rango mayor o más capas que el resto, pero no hay datos de VRAM medidas.
- Latencia y throughput: no disponibles.
- Opciones de despliegue: los ZIP deben descomprimirse y cargarse con el modelo base; no se listan servidores de inferencia específicos ni integraciones con vLLM, TGI, Ollama o llama.cpp (estas herramientas son del ámbito de LLM de texto, no de modelos Chronos).

## Comparativa con modelos similares

| Modelo | Base | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JinDoe0/forecasting-loras` (este) | Chronos-2 y Chronos-2-small | No disponible | No disponible | Other (con licencias por adaptador: Apache-2.0 y MIT) | Hugging Face, ZIP por adaptador |
| `amazon/chronos-2` | Modelo base Chronos-2 | No disponible | No disponible aquí | No disponible en este repo | Hugging Face |
| `autogluon/chronos-2-small` | Modelo base Chronos-2-small | No disponible | No disponible aquí | No disponible en este repo | Hugging Face (AutoGluon) |
| Adaptadores originales por publicador (albertooooz, HarrisDe, nieche, 0xlean) | Chronos-2 / Chronos-2-small | No disponible | No disponible | Apache-2.0 / MIT según autor | Hugging Face |

No hay benchmark ni datos de contexto para comparar en términos de rendimiento.

## Limitaciones y advertencias

- El autor no ha ejecutado ninguna prueba de inferencia; los adaptadores no están validados funcionalmente.
- Los `adapter_config.json` están reconstruidos con campos por defecto omitidos, lo que puede causar discrepancias al cargar contra el base; hay que revisar la configuración upstream.
- Los pesos provienen de terceros y no son propios del repositorio; la responsabilidad sobre calidad recae sobre los publicadores originales.
- La licencia del repositorio es `other` y convive con licencias individuales (Apache-2.0, MIT) de cada adaptador; hay que verificar la licencia del modelo base y la del adaptador antes de uso comercial.
- No se indican idiomas ni capacidades lingüísticas, sesgos ni comportamiento ante datos fuera de distribución; no hay documentación sobre alucinación ni limitaciones de contexto más allá de las del propio Chronos-2.
- Los adaptadores están especializados en dominios muy concretos (carga europea, bitcoin, SPY) y no se debe esperar un rendimiento genérico en series fuera de esas distribuciones.
- El repositorio indica 0 descargas y 0 likes, y fue creado el 2026-12-30; es un artefacto reciente sin comunidad que lo haya validado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JinDoe0/forecasting-loras
- `chronos-2-small-lora-pl-day-ahead.zip`: https://huggingface.co/JinDoe0/forecasting-loras/resolve/main/chronos-2-small-lora-pl-day-ahead.zip?download=true
- Original: https://huggingface.co/albertooooz/chronos-2-small-lora-pl-day-ahead
- `chronos2-lora-eu-load.zip`: https://huggingface.co/JinDoe0/forecasting-loras/resolve/main/chronos2-lora-eu-load.zip?download=true
- Original: https://huggingface.co/HarrisDe/chronos2-lora-eu-load
- `chronos-2-lora-eu-day-ahead.zip`: https://huggingface.co/JinDoe0/forecasting-loras/resolve/main/chronos-2-lora-eu-day-ahead.zip?download=true
- Original: https://huggingface.co/albertooooz/chronos-2-lora-eu-day-ahead
- `chronos-2-small-lora-eu-day-ahead.zip`: https://huggingface.co/JinDoe0/forecasting-loras/resolve/main/chronos-2-small-lora-eu-day-ahead.zip?download=true
- Original: https://huggingface.co/albertooooz/chronos-2-small-lora-eu-day-ahead
- `chronos-2-fine-tuned-LoRA-v2.zip`: https://huggingface.co/JinDoe0/forecasting-loras/resolve/main/chronos-2-fine-tuned-LoRA-v2.zip?download=true
- Original: https://huggingface.co/nieche/chronos-2-fine-tuned-LoRA-v2
- `chronos-2-lora-crypto-hourly.zip`: https://huggingface.co/JinDoe0/forecasting-loras/resolve/main/chronos-2-lora-crypto-hourly.zip?download=true
- Original: https://huggingface.co/albertooooz/chronos-2-lora-crypto-hourly
- `chronos-2-lora-pl-day-ahead.zip`: https://huggingface.co/JinDoe0/forecasting-loras/resolve/main/chronos-2-lora-pl-day-ahead.zip?download=true
- Original: https://huggingface.co/albertooooz/chronos-2-lora-pl-day-ahead
- `chronos-2-spy-1h-lora.zip`: https://huggingface.co/JinDoe0/forecasting-loras/resolve/main/chronos-2-spy-1h-lora.zip?download=true
- Original: https://huggingface.co/0xlean/chronos-2-spy-1h-lora

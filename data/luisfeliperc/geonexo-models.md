# LuisFelipeRC/geonexo-models

## Resumen

GeoNexo CNN v1 es una red neuronal convolucional de pequeno tamano publicada por LuisFelipeRC bajo el identificador `LuisFelipeRC/geonexo-models`. Se trata de un denoiser convolucional (arquitectura `SmallDenoiser`) disenado para estimar muestras enmascaradas en imagenes acusticas de pozo (well logging), un dominio propio de la geociencia. El modelo es un artefacto de investigacion y demostracion, no una herramienta de interpretacion geologica ni de recomendacion operativa.

El modelo recibe dos canales de entrada: la amplitud acustica normalizada y una mascara de valores ausentes, y produce una salida de un solo canal. Segun la propia model card, el CNN no supero a la linea base de OpenCV (Telea) en el pozo de validacion y mostro resultados mixtos en el pozo de test, por lo que su utilidad practica esta acotada a reproducir la demo GeoNexo y evaluar intervalos enmascarados del dataset WAID.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, el tamano del repo es de 0.0 GB y la inferencia es exclusivamente en CPU. Se documenta aqui por rigor, pero no debe considerarse un modelo listo para produccion ni para decisiones operativas en el sector energetico o geocientifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (`SmallDenoiser`): dos canales de entrada, dos bloques Conv2d/ReLU/Dropout2d, salida de un canal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de lenguaje) |
| Tipos de cuantizacion | no disponible (inferencia en CPU, sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (bundle cargado por el runtime CPU de GeoNexo; pesos y sidecars descargados por commit SHA) |

## Arquitectura y entrenamiento

La arquitectura es una CNN pequena denominada `SmallDenoiser`. Toma dos canales de entrada (amplitud acustica normalizada y mascara de valores ausentes) y aplica dos bloques compuestos por Conv2d, ReLU y Dropout2d, con una salida final de un canal. El Dropout2d se usa tambien en inferencia mediante MC Dropout para estimar incertidumbre, aunque la propia model card indica que la discrepancia de MC Dropout no correlaciono de forma util con el error absoluto.

El entrenamiento se realizo con el comando `python -m scripts.train_model --epochs 35 --seed 7`, en dispositivo CPU. Los pozos de entrenamiento fueron tatu22, antilope25 y coala88; la validacion se hizo sobre antilope37 y el test sobre botorosa47. Los datos provienen del Petrobras Wellbore Acoustic Image Database (WAID), muestras AMP00, fijado al commit `f8926d060cac24cdee37563546db85daf06a2859`. Solo se usaron las primeras 240 filas de cada uno de los cinco pozos. Los detalles exactos de revision del dataset, split, semilla, perdidas, semillas de mascara y metricas estan en `geonexo_cnn_v1.metadata.json` y `geonexo_cnn_v1.metrics.json`.

## Capacidades

- Reconstruccion de muestras enmascaradas en imagenes acusticas de pozo (tarea image-to-image).
- Estimacion de valores ausentes a partir de amplitud acustica normalizada y mascara de ausencia.
- Inferencia exclusivamente en CPU.
- Estimacion de incertidumbre via MC Dropout (aunque sin correlacion util demostrada con el error absoluto).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Reproduccion de la demo GeoNexo: el modelo se carga desde el repositorio mediante el runtime CPU de GeoNexo, que resuelve la revision a un commit SHA antes de descargar pesos y sidecars, garantizando una version consistente en cada carga.
- Evaluacion de intervalos enmascarados del dataset WAID: util para comparar el comportamiento del CNN frente a la linea base OpenCV Telea en los pozos de validacion y test documentados.
- Investigacion academica sobre denoising en imagenes de well logging: sirve como punto de partida reproducible (comando de entrenamiento, semilla y split documentados) para experimentos con arquitecturas convolucionales pequenas.
- Estudio de calibracion de incertidumbre con MC Dropout: el modelo y sus metricas permiten analizar por que la discrepancia de MC Dropout no correlaciona con el error absoluto en este dominio.
- Integracion en la aplicacion Streamlit de GeoNexo: la app comprueba periodicamente la rama configurada y ofrece una verificacion manual de actualizaciones, lo que permite desplegar el modelo como componente de demostracion.
- Docencia y formacion en geociencia computacional: ejemplo minimo de pipeline image-to-image con datos publicos de Petrobras y licencia CC BY 4.0, adecuado para practicas de laboratorio.
- No es adecuado para interpretacion geologica, recomendaciones operativas ni decisiones de campo, tal como advierte explicitamente la model card.

## Benchmarks y rendimiento

Resultados de evaluacion sobre pixeles enmascarados, segun la model card:

| Split | Metodo | MAE (dB) | RMSE (dB) |
|---|---|---:|---:|
| Validacion: antilope37 | OpenCV Telea | 1.0706 | 2.8850 |
| Validacion: antilope37 | CNN + MC Dropout | 3.5696 | 4.1593 |
| Test: botorosa47 | OpenCV Telea | 0.2297 | 0.3231 |
| Test: botorosa47 | CNN + MC Dropout | 0.2269 | 0.3268 |

El campo `ssim_global_approx` del JSON de metricas corresponde a `1 - MSE/varianza`, no a un SSIM estandar con ventana, por lo que no debe interpretarse como SSIM convencional.

## Requisitos de hardware

- Inferencia exclusivamente en CPU, segun la model card.
- VRAM estimada: no aplica (no requiere GPU).
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: runtime CPU de GeoNexo (carga el bundle desde Hugging Face resolviendo la revision a un commit SHA) y aplicacion Streamlit asociada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GeoNexo CNN v1 | CNN denoiser image-to-image | no disponible | no aplica | MAE 3.5696 dB (val), 0.2269 dB (test) | cc-by-4.0 | Hugging Face, 0 descargas |
| OpenCV Telea (linea base) | Inpainting clasico | no aplica | no aplica | MAE 1.0706 dB (val), 0.2297 dB (test) | OpenCV (BSD) | Ampliamente disponible |
| Otros modelos de well logging | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada por el autor es frente a la linea base OpenCV Telea, que supera al CNN en validacion y practicamente empata en test. No se dispone de comparaciones con otros modelos de denoising o inpainting en el dominio de well logging.

## Limitaciones y advertencias

- El CNN no supero a la linea base OpenCV Telea en el pozo de validacion (MAE 3.5696 dB frente a 1.0706 dB) y mostro resultados mixtos en el pozo de test.
- La discrepancia de MC Dropout no correlaciono de forma util con el error absoluto, por lo que no debe usarse como medida calibrada de confianza.
- El modelo es un artefacto de investigacion y demostracion; no es una interpretacion geologica ni una recomendacion operativa.
- Los artefactos disponibles usan solo las primeras 240 filas de cada uno de cinco pozos, lo que limita la generalizacion.
- No debe usarse para decisiones operativas.
- El campo `ssim_global_approx` no es un SSIM estandar; no debe reportarse como tal.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero los datos WAID subyacentes requieren mantener la atribucion a Petrobras (Wellbore Acoustic Image Database, muestras AMP00).
- No se incluye codigo de WAID en el bundle del modelo.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero el modelo puede generar reconstrucciones plausibles sin validez geologica.
- Sesgos conocidos: no documentados; la restriccion a cinco pozos y 240 filas introduce un sesgo de muestra evidente.
- Limitaciones de idioma: no aplica (no es un modelo de lenguaje).
- Repositorio con 0 descargas y 0 likes, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LuisFelipeRC/geonexo-models
- Dataset WAID (Petrobras): https://github.com/petrobras/waid
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Commit del dataset WAID referenciado: `f8926d060cac24cdee37563546db85daf06a2859`
- Ficheros de metadatos y metricas citados: `geonexo_cnn_v1.metadata.json`, `geonexo_cnn_v1.metrics.json`

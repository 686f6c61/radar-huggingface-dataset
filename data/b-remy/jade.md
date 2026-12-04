# b-remy/jade

## Resumen

JADE (Joint Architecture for fielD and cosmological parameter Estimation) es un modelo generativo de difusion basado en transformer que resuelve un problema de inferencia de simulación en cosmología: la reconstruccion conjunta del mapa de convergencia de lente gravitacional debil y los parametros cosmologicos a partir de un campo de cizalladura (shear) observado. Lo desarrollan Benjamin Remy, Chihway Chang y Rebecca Willett, y esta descrito en el articulo arXiv:2606.31988. El modelo devuelve muestras de la posterior conjunta p(theta, kappa | gamma_obs), es decir, mapas de convergencia y parametros cosmologicos coherentes entre si, en lugar de estimaciones puntuales.

Tecnicamente es un denoiser transformer de 130,4 millones de parametros que opera directamente en espacio de pixeles. El campo de convergencia se divide en parches y se tokeniza; los parametros cosmologicos se tokenizan tambien, y ambos conjuntos de tokens atraviesan las mismas capas del transformer, de modo que campo y cosmologia se desruidan de forma conjunta. El objetivo de entrenamiento es flow matching con prediccion v, implementado en JAX/Flax (nnx).

Es relevante porque aborda la inferencia de simulacion a escala de surveys cosmologicos (tipo LSST Y10) con un unico modelo que sustituye pipelines separados de reconstruccion de mapa y ajuste de parametros, y porque el checkpoint y el codigo estan publicados con licencia MIT, lo que permite reproducir los resultados del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denoiser en espacio de pixeles (`JADE_B_16`): 12 capas, 768 de dimension oculta, 12 cabezas de atencion, patch size 8, 16 tokens de cosmologia |
| Parametros totales | 130,4 millones (float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el campo de entrada es de 128x128 pixeles tokenizado en parches de 8) |
| Tipos de cuantizacion | no disponible; el checkpoint publicado esta en float32 |
| Idiomas soportados | no aplica (modelo cientifico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | pickle de Python con un `flax.nnx.State` (`JADE_B_16_latest_state.pkl`) mas `config.yaml` |

## Arquitectura y entrenamiento

JADE es un transformer de 12 capas y 768 dimensiones ocultas con 12 cabezas. El mapa de convergencia de 128x128 pixeles se trocea en parches de 8x8, que se proyectan a tokens; los parametros cosmologicos se representan mediante 16 tokens dedicados. Ambos conjuntos de tokens se procesan en las mismas capas de atencion, lo que fuerza al modelo a modelar la dependencia conjunta entre el campo y la cosmologia. El sampler se condiciona al campo de cizalladura observado para producir muestras de la posterior (theta, kappa). El objetivo es flow matching con prediccion v, implementado en `jade/flow.py`.

El entrenamiento usa el conjunto `sbi_lens_full`: 99.999 simulaciones log-normales de 128x128 pixeles, 5x5 grados cuadrados, 5 bins tomograficos, cosmologia wCDM y ruido LSST-Y10. Se entreno desde cero durante 547 epocas con `configs/hybrid.yaml` y despues 202 epocas de finetuning con `configs/finetune.yaml`. El checkpoint publicado (`JADE_B_16_latest`) son los pesos vivos, no la media exponencial de pesos (EMA), y es el usado en el articulo. La innovacion principal es la tokenizacion conjunta de campo y parametros en un unico transformer, que permite inferencia conjunta sin etapas separadas.

## Capacidades

- Generacion de muestras de la posterior conjunta de mapas de convergencia y parametros cosmologicos condicionadas a un campo de cizalladura observado.
- Reconstruccion de mapas de convergencia de lente gravitacional debil a 128x128 pixeles.
- Estimacion de parametros cosmologicos en un modelo wCDM a partir de las mismas muestras.
- Inferencia de simulacion (simulation-based inference) sin likelihood analitica explicita.
- Modelado de correlaciones entre el campo y la cosmologia gracias al desruido conjunto.
- Generacion de muestras diversas (no solo estimaciones puntuales), lo que permite cuantificar incertidumbre.
- No soporta tool calling, agentes, vision general, audio ni capacidades multilingues.

## Casos de uso

- Analisis de surveys de lente gravitacional debil: dado un campo de cizalladura observado por un survey tipo LSST, JADE produce muestras de la posterior del mapa de convergencia y de los parametros cosmologicos en una sola pasada, sustituyendo la cadena separada de reconstruccion de mapa y ajuste de parametros.
- Cuantificacion de incertidumbre cosmologica: al devolver muestras de la posterior en lugar de un punto, permite construir intervalos creibles sobre Omega_m, sigma_8 y el resto de parametros del modelo wCDM.
- Validacion cruzada de pipelines tradicionales: las muestras de JADE pueden compararse con estimaciones de metodos analiticos o de otros metodos de inferencia de simulacion para detectar sesgos en los pipelines clasicos.
- Estudios de correlacion campo-cosmologia: al modelar conjuntamente kappa y theta, permite estudiar dependencias entre la morfologia del mapa de convergencia y los parametros cosmologicos subyacentes.
- Generacion de catalogo de simulaciones sinteticas: el modelo aprendido puede usarse para generar pares (theta, kappa) coherentes con la distribucion de entrenamiento, utiles para pruebas de metodos de analisis.
- Prototipado rapido en investigacion: el checkpoint y el codigo MIT permiten a grupos de cosmologia reproducir el articulo y adaptar el pipeline a otros conjuntos de simulaciones con cambios en la configuracion.
- Docencia y divulgacion tecnica: sirve como ejemplo reproducible de inferencia de simulacion con difusion y flow matching en un dominio cientifico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al articulo arXiv:2606.31988 para los resultados, pero no incluye tablas de metricas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 130,4 millones de parametros en float32, lo que supone aproximadamente 0,5 GB solo de pesos; con activaciones y el sampler de difusion la huella es mayor, pero no se especifica en la informacion disponible.
- GPU recomendadas: no disponible. Por tamano, cualquier GPU con al menos unos pocos GB de VRAM deberia poder cargar los pesos; el cuello de botella real es el sampler de difusion sobre mapas de 128x128.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: JAX/Flax con el codigo del repositorio GitHub (b-remy/jade); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de inferencia de simulacion cosmologica con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El checkpoint es un pickle de Python: cargarlo ejecuta codigo, por lo que solo debe cargarse desde una fuente de confianza.
- El modelo esta entrenado exclusivamente sobre simulaciones log-normales de `sbi_lens_full` (128x128 pixeles, 5x5 grados cuadrados, 5 bins tomograficos, wCDM, ruido LSST-Y10); su validez fuera de esa distribucion de simulacion no esta garantizada.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingues.
- La resolucion del campo esta fijada a 128x128 pixeles y el patch size a 8; no se documenta soporte para otras resoluciones.
- No se han publicado metricas de rendimiento en la informacion disponible, por lo que no es posible evaluar su calidad frente a alternativas sin consultar el articulo.
- La licencia MIT permite uso comercial, pero el modelo es una herramienta de investigacion cosmologica y no un componente listo para produccion.
- No se documentan sesgos en el sentido de modelos de lenguaje, pero si sesgos de modelado derivados de las aproximaciones de las simulaciones de entrenamiento (log-normal, ruido LSST-Y10).

## Enlaces

- Hugging Face: https://huggingface.co/b-remy/jade
- Articulo: https://arxiv.org/abs/2606.31988
- Repositorio GitHub: https://github.com/b-remy/jade
- Pasos de reproduccion del articulo: https://github.com/b-remy/jade/blob/main/paper.md

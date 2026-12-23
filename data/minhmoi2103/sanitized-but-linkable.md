# minhmoi2103/sanitized-but-linkable

## Resumen

Repositorio de checkpoints asociado al estudio "Sanitized but still linkable: patient re-identification in chest radiographs under stronger verifiers and adaptive attackers" (Tran, Tran, Nguyen y Vu, 2026). No es un modelo de lenguaje, sino un conjunto de redes neuronales convolucionales entrenadas sobre NIH ChestX-ray14 para evaluar la re-identificacion de pacientes en radiografias de torax sometidas a tecnicas de saneamiento (sanitization).

El paquete incluye tres familias de pesos: sanitizadores (generadores que degradan la imagen para proteger la privacidad), inversores (U-Net de 32 y 64 canales base que intentan reconstruir la imagen original a partir de la saneada) y verificadores (clasificadores de re-identificacion entrenados en escenarios de referencia e independientes). El objetivo es medir hasta que punto un atacante adaptativo puede seguir vinculando una radiografia saneada con el paciente original, incluso cuando el verificador se ha entrenado sobre las propias imagenes saneadas o invertidas.

Su relevancia es metodologica: proporciona pesos y hashes fijados antes del registro del test en OSF (osf.io/pk3yu), lo que permite reproducir el experimento y auditar afirmaciones de privacidad en datos medicos. El repositorio ocupa 6,3 GB y se distribuye bajo licencia GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales: generador sanitizador (PriCheXy-Net, mu = 0.01), Privacy-Net, inversores U-Net (32 y 64 canales base) y verificadores de re-identificacion |
| Parametros totales | No disponible (depende de cada checkpoint; no se indican recuentos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pth` en precision de entrenamiento) |
| Idiomas soportados | No aplica (entrada de imagen) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch `.pth` (checkpoints individuales) + archivo `SHA256SUMS` |

## Arquitectura y entrenamiento

Los sanitizadores son generadores de imagen que transforman radiografias de torax para reducir la identificabilidad del paciente. El repositorio incluye `prichexy_net.pth`, generador publicado con PriCheXy-Net (mu = 0.01), y `privacy_net.pth`, una Privacy-Net reentrenada para este estudio. Tambien se evaluan lineas base de desenfoque gaussiano (`blur_2`, `blur_1.5`, `blur_1`) con esas desviaciones tipicas en pixeles.

Los inversores son U-Net con 32 canales base (variante `standard`) y 64 canales base (variante `wide`), entrenados para reconstruir la imagen original a partir de la salida del sanitizador. Los verificadores se organizan en dos conjuntos: `reference`, inicializado desde los pesos publicados con PriCheXy-Net, e `independent`, inicializado desde una red preentrenada por separado. Cada verificador se entrena en cuatro regimenes: `raw` (pares sin sanear), `direct` (consultas saneadas contra referencias crudas), `inverted` (consultas tras el inversor estandar) e `inverted_wide` (consultas tras el inversor ancho). Todo el entrenamiento se realizo sobre NIH ChestX-ray14.

## Capacidades

- Saneamiento de radiografias de torax para reducir la re-identificacion del paciente (PriCheXy-Net y Privacy-Net).
- Inversion de imagenes saneadas mediante U-Net para simular ataques adaptativos.
- Verificacion de re-identificacion en escenarios de referencia e independientes, y en regimenes raw, direct, inverted e inverted_wide.
- Evaluacion reproducible mediante hashes fijados antes del registro del test (`SHA256SUMS`).
- No incluye generacion de texto, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Auditoria de privacidad en datasets medicos: usar los verificadores para medir el riesgo residual de re-identificacion tras aplicar un sanitizador a radiografias de torax antes de compartir un dataset.
- Evaluacion de ataques adaptativos: entrenar o aplicar los inversores U-Net para simular un atacante que reconstruye la imagen original y comprobar si el verificador sigue reconociendo al paciente.
- Comparativa de tecnicas de saneamiento: contrastar PriCheXy-Net frente a Privacy-Net y frente a desenfoque gaussiano (`blur_1`, `blur_1.5`, `blur_2`) bajo los mismos verificadores.
- Reproduccion de resultados de investigacion: cargar los pesos con hashes verificados y reproducir las cifras del estudio registrado en OSF.
- Desarrollo de salvaguardas para despliegue clinico: integrar un sanitizador validado en un pipeline de publicacion de imagenes y usar los verificadores como test de regresion de privacidad.
- Formacion y revision metodologica: emplear el codigo y los checkpoints como ejemplo de diseno de evaluacion con verificadores independientes y hashes pre-registrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe la estructura de checkpoints y el protocolo de evaluacion, sin cifras de exactitud, AUC ni tasas de re-identificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 6,3 GB en disco y las redes son CNNs de tamano moderado (U-Net de 32 y 64 canales base), por lo que la inferencia de un checkpoint individual es viable en GPU de consumo.
- GPU recomendadas: no indicadas por el autor; por el tipo de red, cualquier GPU con al menos 8 GB de VRAM es suficiente para inferencia de un unico checkpoint.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4070 o superiores, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch mediante el codigo del repositorio de GitHub (github.com/minhmoidz/sanitized-but-linkable), que lee los archivos desde `weights/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanitized-but-linkable (este repo) | Suite de sanitizadores, inversores y verificadores CNN | No disponible | No aplica | GPL-3.0 | Hugging Face, 6,3 GB |
| PriCheXy-Net | Sanitizador de radiografias de torax | No disponible | No aplica | No disponible en la informacion | github.com/kaipackhaeuser/PriCheXy-Net |
| Privacy-Net | Sanitizador de radiografias de torax | No disponible | No aplica | No disponible en la informacion | Incluido en este repositorio (reentrenado) |
| Desenfoque gaussiano (linea base) | Transformacion de imagen | No aplica | No aplica | No aplica | Implementacion propia |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los verificadores estan disenados para medir la proteccion de privacidad de un sanitizador, no para identificar personas; un uso distinto seria contrario al proposito declarado por el autor.
- El entrenamiento se limita a NIH ChestX-ray14; el comportamiento en otras modalidades, equipos o poblaciones no esta documentado.
- No se publican metricas de rendimiento en la model card, por lo que no es posible evaluar su eficacia sin ejecutar el codigo.
- La licencia GPL-3.0 impone obligaciones de copyleft en caso de redistribucion o integracion en productos derivados; conviene revisar su compatibilidad con el uso previsto.
- El repositorio contiene checkpoints de modelos de vision, no un modelo de lenguaje: no ofrece generacion de texto, tool calling ni capacidades de agente.
- La fecha de creacion indicada (2026-12-15) y las referencias al estudio de 2026 deben tratarse como datos tal cual aparecen en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/minhmoi2103/sanitized-but-linkable
- Codigo: https://github.com/minhmoidz/sanitized-but-linkable
- PriCheXy-Net: https://github.com/kaipackhaeuser/PriCheXy-Net
- Registro del test en OSF: https://osf.io/pk3yu

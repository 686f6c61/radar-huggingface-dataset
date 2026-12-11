# BillyLiang/MDRAMP

## Resumen

MDRAMP es un conjunto de pesos y artefactos de inferencia para el cribado computacional de peptidos antimicrobianos (AMP). Lo publica el usuario BillyLiang en Hugging Face bajo licencia Apache 2.0, y forma parte del ecosistema del proyecto de software MDRAMP alojado en GitHub, que fija la revision concreta de estos assets mediante un manifiesto de descarga. No es un modelo de lenguaje generalista: es una pila de modelos especializados (expertos de actividad, membrana e interaccion proteica, un cabezal de estimacion de MIC y una politica generativa autorregresiva) orientada a puntuar y disenar secuencias peptidicas.

El repositorio expone dos roles. BaseModel agrupa expertos y un generador autorregresivo entrenados con datos publicos, con un panel de referencia de 575 proteinas; sus puntuaciones de actividad requieren calibracion. FinalModel incorpora expertos calibrados, un cabezal de MIC entrenado con preferencias, un panel reducido de 162 secuencias proteicas representativas de cuatro especies bacterianas y una politica de generacion preentrenada que se reutiliza y se reordena con el modelo de puntuacion actual.

La relevancia del artefacto esta en su enfoque de evaluacion: el autor documenta una validacion de sensibilidad del panel proteico (correlacion de Spearman de 0,9982 frente al conjunto completo de 205 accesiones elegibles y de 0,7696 frente al panel anterior de 575 proteinas sobre 200 sondas publicas), pero reconoce explicitamente que la validacion independiente de las predicciones de MIC para peptidos nuevos sigue abierta. El tamano del repositorio es de 2,0 GB y la libreria declarada es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila de modelos: expertos de actividad, membrana e interaccion proteica; cabezal de MIC sobre embeddings ESM3; politica generativa autorregresiva |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo sobre secuencias de proteinas y peptidos, no texto natural) |
| Licencia | Apache 2.0 (los recursos externos de ESM3 quedan sujetos a su propia licencia y condiciones de acceso) |
| Formato de pesos | pesos PyTorch; manifiesto con tamanos y hashes SHA-256 en `checksums.json`; assets externos referenciados en `external_assets.json` |

## Arquitectura y entrenamiento

La arquitectura no es un transformer unico, sino una composicion de componentes con roles diferenciados. BaseModel contiene expertos que producen puntuaciones de prior de actividad, de membrana y de interaccion proteina-proteina, junto con un generador autorregresivo entrenado sobre datos publicos. FinalModel anade la calibracion de los expertos de actividad e interaccion, comparte el experto de membrana, incorpora un cabezal de MIC y conserva una politica de generacion preentrenada que se reutiliza en lugar de reentrenarse.

El cabezal de MIC combina embeddings de ESM3, 32 descriptores escalados y las salidas de tres expertos. Segun la model card, sus valores predichos reflejan etiquetas ajustadas y preferencias de ranking, lo que implica un entrenamiento con senal de preferencia sobre el objetivo de estimacion. El generador no se entrena de cero: se apoya en una politica existente y FinalModel reordena su salida con el modelo de puntuacion vigente. El panel de referencia proteico varia entre roles: 575 proteinas en BaseModel y 162 secuencias distintas de cuatro especies bacterianas en FinalModel, tres de ellas procedentes de la Database of Essential Genes (DEG) y una de un proteoma de referencia de UniProt. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO mas alla de la mencion a preferencias de ranking.

## Capacidades

- Puntuacion de secuencias peptidicas con fines de investigacion en peptidos antimicrobianos.
- Estimacion de concentracion inhibitoria minima (MIC) mediante un cabezal calibrado sobre embeddings ESM3 y descriptores derivados.
- Puntuacion de prior de actividad, de interaccion con membrana y de interaccion proteica a traves de expertos especializados.
- Generacion autorregresiva de secuencias peptidicas candidatas, con reordenacion posterior por el modelo de puntuacion.
- Evaluacion de sensibilidad frente a paneles de proteinas de referencia de distinto tamano (575 y 162 proteinas; conjunto completo de 205 accesiones elegibles).
- Integracion con el software MDRAMP mediante linea de comandos (`python main.py predict --input demo/predict.fasta`).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues de texto natural; su dominio es la secuencia proteica.

## Casos de uso

- Cribado virtual de bibliotecas de peptidos: el modelo puntua cada secuencia candidata con los expertos de actividad, membrana e interaccion, lo que permite priorizar un subconjunto reducido antes de la sintesis y el ensayo en laboratorio.
- Priorizacion de candidatos con estimacion de MIC: el cabezal de FinalModel ordena peptidos por actividad antimicrobiana esperada, util para decidir que compuestos entran en la siguiente fase experimental.
- Generacion de peptidos candidatos: la politica autorregresiva propone secuencias nuevas que despues se reordenan con el modelo de puntuacion, alimentando ciclos de diseno-evaluacion.
- Analisis de especificidad por especie bacteriana: el panel de 162 proteinas representativas de cuatro especies permite evaluar como cambia la puntuacion de interaccion segun el proteoma de referencia empleado.
- Reproduccion de experimentos computacionales: los checksums SHA-256 y el manifiesto de assets externos permiten fijar la revision exacta de pesos y recursos ESM3 para replicar resultados.
- Filtrado previo en pipelines de descubrimiento de farmacos: integrado en el software MDRAMP, el modelo actua como etapa de scoring automatizada dentro de un flujo mayor de seleccion de candidatos.
- Auditoria de sensibilidad del panel de referencia: los resultados de correlacion de rangos permiten estudiar cuanto depende la clasificacion de candidatos del panel proteico elegido.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Correlacion de rangos de puntuacion de interaccion, panel de 162 representantes frente a las 205 accesiones elegibles (200 sondas publicas) | Spearman 0,9982 |
| Correlacion de rangos frente al panel anterior de 575 proteinas (200 sondas publicas) | Spearman 0,7696 |
| Validacion independiente de predicciones de MIC para peptidos nuevos | Abierta, no completada |

Los resultados publicados en la informacion disponible corresponden exclusivamente a la sensibilidad del panel proteico, no al rendimiento predictivo del modelo frente a mediciones experimentales de MIC. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 2,0 GB, pero parte del peso corresponde a recursos externos de ESM3 cuyo consumo no se detalla.
- GPU recomendadas: no disponible. La model card no especifica requisitos de GPU para el scoring ni para el generador.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; la presencia de embeddings ESM3 y de varios expertos sugiere que conviene verificar el consumo real antes de desplegar en tarjetas de gama media.
- Opciones de despliegue: el software MDRAMP con sus dependencias PyTorch y el snapshot de ESM3 instalado en `assets/shared/esm3/`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MDRAMP | Scoring y generacion de peptidos antimicrobianos con expertos y cabezal de MIC sobre ESM3 | no disponible | no disponible | Apache 2.0 | Hugging Face y GitHub |
| ESM3 | Modelo de proteinas de uso general; MDRAMP depende de sus embeddings | no disponible en la informacion proporcionada | no disponible | Licencia propia de ESM3, con posibles requisitos de acceso autenticado | Disponible a traves de su distribucion original |

No se dispone de datos suficientes en la informacion proporcionada para comparar MDRAMP con otras herramientas especializadas de prediccion de AMP o de MIC en terminos de parametros, contexto o rendimiento predictivo.

## Limitaciones y advertencias

- Las salidas del modelo no constituyen una medicion experimental de MIC, ni evidencia de eficacia clinica, ni una garantia de seguridad para el hospedador; la propia model card lo advierte de forma explicita.
- La validacion independiente de las predicciones de MIC para peptidos nuevos esta pendiente, por lo que el rendimiento predictivo real no esta cuantificado.
- Las puntuaciones de BaseModel requieren calibracion; usar ese rol sin calibrar puede producir estimaciones de actividad sesgadas.
- La correlacion de rangos cae de 0,9982 a 0,7696 al comparar con el panel anterior de 575 proteinas, lo que indica sensibilidad relevante a la eleccion del panel de referencia.
- La dependencia de ESM3 introduce restricciones adicionales: sus recursos pueden exigir una cuenta autenticada y estan sujetos a su licencia y condiciones de acceso originales, distintas de la Apache 2.0 del repositorio.
- El repositorio no declara idiomas ni contexto textual porque su dominio son secuencias proteicas; no debe emplearse como modelo de lenguaje.
- No se documentan sesgos conocidos, riesgos de alucinacion en el sentido habitual ni restricciones comerciales adicionales mas alla de las derivadas de ESM3.
- Para produccion, conviene fijar la revision exacta mediante `checksums.json` y `external_assets.json` y verificar la integridad de los pesos antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BillyLiang/MDRAMP
- Software MDRAMP en GitHub: https://github.com/SiyiPeng66/MDRAMP

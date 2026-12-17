# 0yuv/0yuv

## Resumen

La ficha del repositorio `0yuv/0yuv` en Hugging Face no describe un modelo de lenguaje, sino una página de autor que actúa como índice de un ecosistema de modelos, datasets y Spaces orientados a biomedicina, TinyML y cuantización. El perfil pertenece al autor 0yuv, que se presenta como desarrollador centrado en "inteligencia sintética", biología in silico y biocomputación, con especialidad declarada en optimización, reducción de tamaño y aceleración de modelos de machine learning manteniendo o mejorando la precisión.

El contenido público del repositorio no incluye pesos, arquitectura, tokenizador ni configuración de inferencia para un modelo concreto con el identificador `0yuv/0yuv`. Los artefactos reales a los que apunta son modelos satélite como `ecg-tinyml-int8` (clasificador de latidos ECG de cinco clases AAMI, cuantizado a int8), `gin-esol` (red de grafos GIN para solubilidad acuosa) y `eegnet-bci4-2a` (EEGNet para imaginación motora de cuatro clases), junto con datasets y Spaces interactivos.

Su relevancia es limitada como modelo en sí, pero resulta útil como punto de entrada a un conjunto de recursos reproducibles de TinyML biomédico con kernels de inferencia en C y métricas publicadas frente a líneas base. Cualquier evaluación técnica debe dirigirse a los repositorios específicos de cada modelo, no a este identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una página de autor, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para este ID; el autor publica modelos satélite en int8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no se publican pesos bajo este ID) |

## Arquitectura y entrenamiento

No se describe ninguna arquitectura de red neuronal bajo el identificador `0yuv/0yuv`. El README funciona como portada del perfil y enumera proyectos separados: un clasificador ECG cuantizado a int8 con kernel de inferencia en C verificado bit a bit contra el modelo entrenado; una red de grafos GIN para solubilidad acuosa con RMSE de 0,909 frente a 1,603 de una línea base basada en fingerprints (43 % menos de error); y una EEGNet para imaginación motora de cuatro clases con 45,7 % en validación leave-one-subject-out frente a 39,1 % de CSP+LDA.

Tampoco se detallan volúmenes de entrenamiento, composición de datasets ni técnicas de ajuste como RLHF o DPO para este repositorio. Los datasets asociados (`windkessel-waveforms` con 2.000 formas de onda sintéticas de presión arterial, `esol-scaffold-split` con partición Murcko 902/113/113 y `ppg-bp-features` con 657 filas de características de pulso) pertenecen a esos proyectos satélite y no a un modelo entrenado bajo este ID.

## Capacidades

- El repositorio `0yuv/0yuv` no expone capacidades de inferencia propias: no hay pipeline declarado, ni tokenizador, ni pesos.
- Los modelos satélite del autor cubren clasificación de latidos ECG (cinco clases AAMI), predicción de solubilidad acuosa mediante grafos y clasificación de imaginación motora en EEG (cuatro clases).
- Los proyectos se acompañan de kernels de inferencia en C y de Spaces interactivos que ejecutan los modelos en el navegador.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües para este identificador.
- No se declara modo de razonamiento (etiquetas think), visión, audio ni otras modalidades bajo este ID.

## Casos de uso

- Índice de referencia para TinyML biomédico: usar este repositorio como punto de entrada para localizar los modelos satélite del autor (`ecg-tinyml-int8`, `gin-esol`, `eegnet-bci4-2a`) y sus datasets asociados, en lugar de como modelo a desplegar.
- Clasificación de latidos ECG en dispositivos embebidos: el modelo `ecg-tinyml-int8` del mismo autor reduce el tamaño 3,8 veces a cambio de 0,30 puntos de precisión, lo que encaja en microcontroladores con memoria limitada.
- Predicción de solubilidad acuosa en química médica: `gin-esol` ofrece un RMSE de 0,909 frente a 1,603 de una línea base con fingerprints, útil para cribado temprano de candidatos.
- Clasificación de imaginación motora en interfaces cerebro-computador: `eegnet-bci4-2a` reporta 45,7 % en leave-one-subject-out frente a 39,1 % de CSP+LDA, aplicable a prototipos de BCI de cuatro clases.
- Reproducción de resultados: los datasets `esol-scaffold-split` y `ppg-bp-features` permiten reconstruir los benchmarks publicados por el autor desde datos públicos.
- Demostraciones interactivas en navegador: los Spaces `windkessel-card`, `ecg-silicon`, `bp-calibration` y `cortical-column` sirven para validar conceptos de fisiología computacional sin infraestructura propia.
- Evaluación de cuantización int8: el par modelo original frente a versión int8 con kernel C verificado bit a bit es un caso práctico para estudiar el compromiso precisión-tamaño en despliegues TinyML.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para el identificador `0yuv/0yuv` en la información disponible. Los datos que aparecen en el README corresponden a modelos satélite del mismo autor y se recogen a continuación como referencia:

| Modelo satélite | Metrica | Resultado | Linea base |
|---|---|---|---|
| ecg-tinyml-int8 | Precision AAMI cinco clases | 0,30 puntos por debajo del original a cambio de 3,8x menos tamano | Modelo sin cuantizar |
| gin-esol | RMSE solubilidad acuosa | 0,909 | 1,603 (fingerprints) |
| eegnet-bci4-2a | Precision leave-one-subject-out | 45,7 % | 39,1 % (CSP+LDA) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para `0yuv/0yuv`, al no publicarse pesos ni arquitectura.
- GPU recomendadas: no disponible; los modelos satélite son de tipo TinyML y están pensados para CPU y microcontroladores, no para GPU de datacenter.
- Compatibilidad con GPU de consumo: no aplica al identificador principal; los modelos satélite del autor están diseñados para ejecutarse en dispositivos de muy baja potencia.
- Opciones de despliegue: los proyectos satélite incluyen kernels de inferencia en C y Spaces de Hugging Face ejecutables en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El identificador `0yuv/0yuv` no corresponde a un modelo con arquitectura ni parámetros comparables, por lo que no procede establecer una comparativa con alternativas de la misma categoría. Como referencia interna del propio autor, los modelos satélite se comparan con líneas base clásicas (fingerprints para solubilidad, CSP+LDA para EEG) según los datos del README.

## Limitaciones y advertencias

- El repositorio `0yuv/0yuv` no contiene pesos, tokenizador ni configuración de inferencia; no debe tratarse como un modelo desplegable.
- No se declaran idiomas soportados, sesgos conocidos ni riesgos de alucinación porque no hay un modelo de lenguaje asociado a este ID.
- Las métricas del README pertenecen a modelos satélite y no deben atribuirse a `0yuv/0yuv`.
- La licencia MIT es permisiva y permite uso comercial, pero conviene verificar la licencia de cada modelo satélite de forma individual antes de integrarlo en producción.
- Los modelos biomédicos del autor (ECG, EEG, solubilidad) son prototipos de investigación; no se declara validación clínica ni regulatoria, por lo que no deben usarse en diagnóstico médico sin evaluación adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa por parte de la comunidad.
- Las fechas de creación y actualización (diciembre de 2026) son posteriores a la fecha habitual de consulta; conviene verificar la vigencia del contenido antes de citarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0yuv/0yuv
- Modelo satélite ECG: https://huggingface.co/0yuv/ecg-tinyml-int8
- Modelo satélite GIN: https://huggingface.co/0yuv/gin-esol
- Modelo satélite EEGNet: https://huggingface.co/0yuv/eegnet-bci4-2a
- Dataset Windkessel: https://huggingface.co/datasets/0yuv/windkessel-waveforms
- Dataset ESOL scaffold split: https://huggingface.co/datasets/0yuv/esol-scaffold-split
- Dataset PPG-BP features: https://huggingface.co/datasets/0yuv/ppg-bp-features
- Space Windkessel card: https://huggingface.co/spaces/0yuv/windkessel-card
- Space ECG silicon: https://huggingface.co/spaces/0yuv/ecg-silicon
- Space BP calibration: https://huggingface.co/spaces/0yuv/bp-calibration
- Space Cortical column: https://huggingface.co/spaces/0yuv/cortical-column
- GitHub del autor: https://github.com/0yuv
- Sitio web del autor: https://0yuv.com

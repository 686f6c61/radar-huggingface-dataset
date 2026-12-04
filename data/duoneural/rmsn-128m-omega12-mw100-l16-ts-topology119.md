# DuoNeural/RMSN-128M-Omega12-mw100-L16-TS-Topology119

## Resumen

RMSN-128M-Omega12-mw100-L16-TS-Topology119 es un modelo de lenguaje de 128,5 millones de parametros publicado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). Se trata de una arquitectura experimental de investigacion que se aparta del transformer convencional y explora una formulacion basada en sistemas dinamicos resonantes con estructura de haz (sheaf) y formulacion metriplectica. El modelo pertenece a la familia "Wave-170", concretamente a la zona de coexistencia de alto M_w, y se identifica como una variante "true-silent" (TS) con topologia numero 119.

La relevancia del modelo es fundamentalmente de investigacion: no es un modelo orientado a produccion ni compite en tareas de generacion de texto estandar. Su interes reside en la exploracion de dinamicas de entrenamiento estables (propiedad de Lyapunov estable al 100% en los ultimos 1000 pasos) y en el estudio de como distintas semillas producen estados TS que coexisten con otras fases para una misma configuracion (D, L, M_w). El repositorio tiene 1,5 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

La model card es extremadamente escueta en cuanto a capacidades funcionales: no documenta idiomas soportados, casos de uso, benchmarks estandar ni detalles de entrenamiento mas alla de los hiperparametros de arquitectura y la perplejidad de validacion. Esta ficha refleja esa escasez de informacion de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), no transformer convencional |
| Parametros totales | 128,5 M (D=800, L=16) |
| Parametros activos | M_eff = 3 (M_w = 100) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 1,5 GB) |

## Arquitectura y entrenamiento

La arquitectura RMSN (Resonant Metriplectic Sheaf Network) se describe en la model card mediante los hiperparametros D=800 (dimension del modelo), L=16 (numero de capas) y M_w=100 (ancho de modulos), con un valor efectivo M_eff=3. La configuracion incluye "solitones" en las posiciones [L0, {L7, L8}, L15], es decir, un singleton en la capa 0, un doblete en las capas 7-8 y un singleton terminal en la capa 15. Esta estructura sugiere una organizacion por capas con nodos resonantes diferenciados, aunque la model card no detalla el mecanismo interno de atencion, agregacion ni el papel exacto de la formulacion metriplectica.

En cuanto al entrenamiento, solo se documenta la perplejidad de validacion (val_ppl = 80,7) y la estabilidad dinamica: el indicador de Lyapunov se mantiene estable en el 100% de los ultimos 1000 pasos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card menciona que la topologia 119 pertenece a la "Wave-170 (High-M_w Coexistence Zone)" y que semillas distintas con la misma configuracion (D, L, M_w) producen estados TS coexistentes con otras fases, lo que apunta a un interes en la reproducibilidad y la dinamica de fases del entrenamiento mas que en capacidades de lenguaje.

## Capacidades

- Generacion de texto: no documentada explicitamente; el modelo se etiqueta como language-model pero la model card no describe tareas concretas.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision o audio: no soportado segun la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declara ningun idioma.
- Capacidades especiales: estado "true-silent" (TS) y dinamica resonante estable; orientado a investigacion en dinamica de entrenamiento.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas para estudiar redes resonantes con estructura de haz y formulacion metriplectica, comparando su dinamica con la de transformers de tamano similar.
- Estudio de estabilidad de entrenamiento: el indicador de Lyapunov estable permite analizar tecnicas de regularizacion dinamica y su efecto en la convergencia, util para investigadores que trabajan en optimizacion no convencional.
- Analisis de reproducibilidad y fases de entrenamiento: la distincion entre semillas que producen estados TS frente a otras fases resulta adecuada para estudios de sensibilidad a la inicializacion en configuraciones (D, L, M_w) fijas.
- Experimentos de perplejidad controlada: con val_ppl = 80,7 en un modelo de 128,5 M, puede emplearse como referencia en estudios comparativos de eficiencia de parametros, siempre que se disponga de los datos de validacion.
- Docencia e investigacion academica: por su licencia Apache 2.0 y tamano reducido, es viable en entornos universitarios para ilustrar arquitecturas no convencionales y dinamicas de sistemas.
- Prototipado de tecnicas de interpretabilidad: la estructura de solitones por capas ([L0, {L7,L8}, L15]) ofrece puntos de analisis para estudiar representaciones internas y flujos de informacion entre capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perplejidad de validacion:

| Metrica | Valor |
|---|---|
| val_ppl | 80,7 |
| Estabilidad de Lyapunov (ultimos 1000 pasos) | 100% estable |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra prueba estandar, por lo que no es posible comparar su rendimiento funcional con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 128,5 M de parametros en precision FP32 se requieren aproximadamente 0,5 GB de pesos; en FP16, unos 0,26 GB. El repo de 1,5 GB sugiere que puede incluir estados de optimizador u otros artefactos de entrenamiento.
- GPU recomendadas: no documentadas. Por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) seria suficiente para los pesos, aunque la arquitectura no convencional puede no estar soportada por los runners estandar.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de parametros, pero no hay confirmacion oficial ni herramientas de inferencia publicadas.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura RMSN con pesos PyTorch personalizados, es probable que requiera codigo propio del autor para la inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma familia RMSN ni resultados que permitan una comparacion funcional con transformers de tamano similar (por ejemplo, modelos de 125 M como GPT-Neo-125M o Pythia-160M). La comparacion por parametros seria posible pero careceria de sentido sin datos de rendimiento en tareas estandar.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre capacidades: no se declaran idiomas, tareas, contexto ni formato de prompt, lo que impide un uso fiable en produccion.
- Riesgo elevado de alucinacion y comportamiento impredecible: al no haber ajuste por instrucciones documentado ni evaluaciones funcionales, no se recomienda su uso en aplicaciones de cara al usuario.
- Arquitectura no estandar: la ausencia de soporte en frameworks de inferencia habituales complica el despliegue y la integracion.
- Sesgos desconocidos: no se documenta la composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto efectiva.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; el uso comercial de un modelo sin evaluacion funcional es desaconsejable.
- Modelo de investigacion con cero adopcion registrada (0 descargas, 0 likes): no existe comunidad ni soporte que permita resolver problemas de integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DuoNeural/RMSN-128M-Omega12-mw100-L16-TS-Topology119
- Perfil del autor: https://huggingface.co/DuoNeural
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.

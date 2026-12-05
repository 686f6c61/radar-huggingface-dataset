# fusion-world-model/linear-ridge_1m_c-shots

## Resumen

`linear-ridge_1m_c-shots` es el punto de control de referencia de TokaWorld-Bench, un banco de pruebas para modelos del mundo aplicados a plasmas de tokamak. Lo publica el colectivo `fusion-world-model` y no es una red neuronal: es una regresion ridge autoregresiva ajustada sobre ventanas de datos experimentales de tokamak, utilizada como fila de control frente a 54 lineas base entrenadas (3 arquitecturas x 3 presupuestos de parametros x 6 recetas).

Su interes es metodologico. Con solo 293.362 numeros (muy por debajo del presupuesto de 1M del banco), sirve como referencia lineal contra la que medir si los modelos mas complejos aportan habilidad predictiva real sobre series temporales de descargas de plasma. La receta concreta es la (c), restringida a descargas (shots) como unica fuente de entrada.

El modelo se distribuye como un unico fichero PyTorch (`final.pt`) con su configuracion y el registro de seleccion del hiperparametro de regularizacion. No es un modelo de lenguaje ni un modelo generativo de proposito general: su dominio es la prediccion de senales de diagnostico de plasma en tokamak, y su uso previsto es la evaluacion comparativa dentro del ecosistema `tokaworld-evaluation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion ridge autoregresiva sobre ventanas de series temporales (modelo lineal) |
| Parametros totales | 293.362 numeros (coeficientes del ajuste ridge) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana definida en la receta (c) del banco) |
| Tipos de cuantizacion | no disponible (pesos en precision de PyTorch; no se documentan variantes GGUF ni INT8) |
| Idiomas soportados | no aplicable (modelo numerico sobre series temporales, no procesa texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`final.pt`), mas `config.json`, `selection.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo es una regresion ridge con formulacion autoregresiva: predice el siguiente paso de las ventanas de senales de plasma a partir de las entradas definidas por la receta (c), que en esta variante usa unicamente descargas (`c-shots`). No hay capas ocultas, atencion ni mecanismo de estado; la "arquitectura" se reduce a una matriz de coeficientes ajustada por minimos cuadrados regularizados sobre el conjunto de entrenamiento.

El hiperparametro `alpha` se eligio mediante una regla de seleccion documentada: se puntua la cuadricula central de valores de alpha con la metrica Evaluation 1 sobre la particion completa de validacion, se resuelve el empate a favor del alpha mayor y se extiende la busqueda un valor a la vez mas alla del mejor extremo. El resultado es un unico ajuste, sin ejecuciones con distintas semillas. Los datos de entrenamiento proceden de FAIR-MAST (UKAEA), HDB5 (International Global H-Mode Confinement Database), PR08 (ITPA multi-tokamak profile database), la Open Density Limit Database de Alcator C-Mod y la base de datos de transiciones L-H de TCV.

## Capacidades

- Prediccion autoregresiva de series temporales de senales de diagnostico de plasmas de tokamak.
- Modelado del siguiente paso sobre ventanas de descargas, condicionado por las entradas de la receta (c).
- Actua como referencia lineal de habilidad predictiva (Evaluation 1) dentro de TokaWorld-Bench.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesa texto.
- No dispone de modo de razonamiento, vision ni audio.
- Se carga y puntua mediante el paquete `tokaworld-evaluation`.

## Casos de uso

- Referencia de control en experimentos de modelado del mundo: se ejecuta junto a las 54 lineas base entrenadas para cuantificar cuanto mejora cada arquitectura sobre una regresion lineal con el mismo presupuesto de parametros.
- Validacion de pipelines de evaluacion: al ser un ajuste unico y determinista, sirve para comprobar que el codigo de `tokaworld-evaluation` reproduce puntuaciones estables antes de lanzar barridos con modelos neuronales.
- Analisis de senales de tokamak a corto plazo: predice el siguiente paso de ventanas de diagnostico para estudiar la predictibilidad lineal de las senales de plasma en un regimen dado.
- Estudio de sensibilidad al hiperparametro de regularizacion: el registro `selection.json` permite reproducir la curva de seleccion de alpha y analizar como varia la habilidad con la regularizacion.
- Linea base en publicaciones: cualquier trabajo que proponga un modelo del mundo para tokamaks puede citar esta fila como el suelo lineal contra el que se mide la mejora.
- Docencia y prototipado: por su tamano minimo (293.362 numeros) y su licencia abierta, es util para introducir a estudiantes en la evaluacion de modelos predictivos sobre datos de fusion sin requerir GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el ajuste se selecciono por la mejor habilidad Evaluation 1 sobre la particion completa de validacion, pero no incluye la puntuacion numerica ni comparaciones con las lineas base del banco.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; el fichero `final.pt` contiene 293.362 numeros y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no requiere GPU; la inferencia es una multiplicacion de matrices de tamano trivial que se ejecuta en CPU en milisegundos.
- Cabe en cualquier GPU de consumo y en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo y el paquete `tokaworld-evaluation` (`python download_models.py --models linear-ridge_1m_c-shots`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma documentada; por la naturaleza del modelo, la latencia por ventana es despreciable frente al coste de carga de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| linear-ridge_1m_c-shots | 293.362 numeros | no disponible | Referencia lineal para series temporales de tokamak | CC BY-SA 4.0 | Hugging Face |
| Lineas base entrenadas de TokaWorld-Bench (54) | hasta 1M | no disponible | Modelos del mundo para tokamak (3 arquitecturas x 3 presupuestos x 6 recetas) | no disponible | no disponible en la informacion proporcionada |
| Otros modelos del mundo para fusion | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables fuera del propio banco TokaWorld-Bench.

## Limitaciones y advertencias

- Es un modelo lineal: no captura relaciones no lineales ni dependencias de largo alcance en las senales de plasma.
- Su habilidad predictiva esta acotada por la ventana y las entradas de la receta (c); no es un simulador fisico ni sustituye a codigos de transporte o equilibrio.
- Entrenado exclusivamente con datos de descargas (`c-shots`); no incorpora las otras fuentes de la receta completa.
- El ajuste es unico y sin semillas: no hay estimacion de varianza entre ejecuciones.
- No hay resultados de benchmarks publicados que permitan juzgar su calidad absoluta.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual: los trabajos derivados deben distribuirse bajo la misma licencia, lo que puede condicionar su uso en productos propietarios.
- Los datos de entrenamiento incluyen PR08, que no tiene licencia formal y se distribuye "tal cual", con la unica obligacion de citar; conviene revisar los terminos de cada fuente antes de un uso comercial.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo ni tareas de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fusion-world-model/linear-ridge_1m_c-shots
- Repositorio de evaluacion: https://github.com/prometheus-eval/tokaworld-evaluation
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- FAIR-MAST (UKAEA), Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440: doi:10.1109/TPS.2025.3583419
- FAIR-MAST, Jackson et al. 2024, SoftwareX 27, 101869: doi:10.1016/j.softx.2024.101869
- HDB5, Verdoolaege et al. 2021, Nucl. Fusion 61, 076006: doi:10.1088/1741-4326/abdb91
- PR08, Roach et al. 2008, Nucl. Fusion 48, 125001: doi:10.1088/0029-5515/48/12/125001
- Open Density Limit Database (MIT PSFC): https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database, Labit y Pau (2025): doi:10.5281/zenodo.14996664
- Labit et al., Plasma Phys. Control. Fusion (2025): doi:10.1088/1361-6587/adc8ce

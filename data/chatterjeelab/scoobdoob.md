# ChatterjeeLab/ScooBDoob

## Resumen

ScooBDoob no es un modelo de lenguaje, sino un paquete de software cientifico publicado en el repositorio ChatterjeeLab de Hugging Face. Implementa un metodo para muestrear trayectorias en un modelo de estados de Markov (MSM, por sus siglas en ingles) ajustado, de forma que las trayectorias terminen en un ensamble conformacional concreto en un tiempo especificado. Variando los pesos sobre estados intermedios se pueden comparar rutas alternativas hacia un mismo punto final.

El paquete incluye modulos de condicionamiento, construccion de MSM y analisis, junto con scripts de reproduccion de las figuras de un articulo cientifico (analisis de Muller-Brown, robustez de Aib9 y p53 Y220C), pruebas numericas y resultados guardados. El repositorio ocupa 0,0 GB y no contiene pesos de red neuronal, tokenizador ni configuracion de inferencia.

Aunque aparece indexado en Hugging Face con el tag `region:us`, no es un modelo base ni un modelo ajustado: no hay pipeline, no hay licencia declarada y no hay idiomas declarados. Su relevancia es para investigacion en dinamica molecular y muestreo conformacional, no para tareas de procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: paquete de software de analisis (MSM y muestreo de trayectorias), no una red neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene codigo Python, resultados numericos y scripts de figuras) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento en el sentido habitual de un modelo de IA. El nucleo del paquete es un algoritmo de muestreo condicionado sobre un modelo de estados de Markov ajustado a datos de dinamica molecular. El directorio `scoobdoob/` agrupa las funciones de condicionamiento, construccion de MSM y analisis; `make_*.py` y `paper_figures/` contienen los analisis y graficas del articulo; `analysis/` y `data/` guardan analisis de sensibilidad y resultados numericos; y `tests/` contiene comprobaciones de correccion numerica.

El flujo de trabajo documentado incluye la generacion de trayectorias de Langevin sobreamortiguado para el potencial de Muller-Brown (12 trayectorias, 250.000 pasos cada una, paso temporal 0,0002, temperatura inversa 0,06, guardando cada cinco pasos), la preparacion de la trayectoria de Aib9 mediante el flujo de OpenMM publicado por Mehdi et al. (2022) (aproximadamente 223 ns continuos a 500 K con paso de 2 fs, registrando los nueve angulos phi y psi de esqueleto cada 0,2 ps con PLUMED) y el analisis de p53 Y220C con validacion cruzada de trayectorias retenidas. Los datos brutos de trayectorias MD no se distribuyen en el paquete; solo se incluyen resultados numericos pequenos y puntuaciones de docking, con los ficheros de entrada adicionales listados en `INPUTS.tsv`.

## Capacidades

- Muestreo de trayectorias condicionadas en un MSM ajustado, con punto final y tiempo de llegada especificados.
- Comparacion de rutas alternativas hacia un mismo ensamble conformacional mediante reponderacion de estados intermedios.
- Construccion y ajuste de modelos de estados de Markov a partir de caracteristicas conformacionales.
- Analisis de sensibilidad, incluido un barrido de suelo de densidad (`analysis/mb_floor_sensitivity/analyze.py`) con comprobacion exacta de modelo finito (`--validate`).
- Analisis de robustez y barrido de parametros kappa para Aib9 (`validate_aib9.py`, `aib9_kappa_sweep.py`).
- Validacion cruzada retenida de trayectorias para p53 Y220C (`trajectory_cv_tilt.py`, `summarize_trajectory_cv_tilt.py`) con valores de `--k` de 75, 100 o 150 y semillas 0, 1 o 2.
- Generacion de figuras del articulo a partir de resultados en cache (`run_cached_figures.py`, con filtros `--only mb`, `--only aib9_robustness`, `--only p53`).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Analisis de rutas de plegamiento en potenciales de juguete: el script `make_mb_panels.py` permite comparar rutas condicionadas frente a muestreo incondicional en el potencial de Muller-Brown, util para validar metodos de muestreo antes de aplicarlos a sistemas reales.
- Estudio de la dinamica conformacional de peptidos: con la trayectoria de Aib9 preparada mediante OpenMM y PLUMED, el paquete permite evaluar la robustez del muestreo condicionado y barrer el parametro kappa para medir sensibilidad.
- Descubrimiento de sitios de union en p53 Y220C: los resultados incluidos y los scripts de preferencia de docking (`paper_figures/data/p53_preference_data.py --splits 400`) permiten analizar preferencias de union y comparar rutas hacia conformaciones con bolsillo abierto.
- Validacion metodologica con datos retenidos: `trajectory_cv_tilt.py` con `--k` 75, 100 o 150 y semillas 0, 1 o 2 sirve para comprobar que el condicionamiento no sobreajusta a las trayectorias de entrenamiento, usando los pares observable/umbral `site_drug`/0,5, `site_volume`/300,865 y `site_apolar`/55,551.
- Reproducibilidad de articulos cientificos: `run_cached_figures.py` regenera las figuras principales desde resultados guardados, lo que facilita la verificacion independiente de las conclusiones publicadas.
- Integracion en pipelines de analisis de simulacion: las funciones de `scoobdoob/` se pueden importar como biblioteca Python 3.10 o superior para construir MSM y muestrear trayectorias dentro de flujos propios de investigacion.
- Pruebas de regresion numerica: la suite `tests/` ejecutable con `pytest` sirve como referencia de correccion numerica al modificar o extender el codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K. El paquete incluye resultados numericos de los analisis de Muller-Brown, Aib9 y p53, pero no se proporcionan cifras concretas de rendimiento en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es codigo Python de analisis numerico, no un modelo con pesos.
- GPU recomendadas: no disponible. El paquete no declara requisitos de GPU; la generacion de trayectorias MD de Muller-Brown y el flujo de OpenMM para Aib9 son los pasos con mayor coste computacional y pueden beneficiarse de GPU, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. El despliegue es mediante Python 3.10 o superior con `python -m pip install -r requirements.txt` y ejecucion de scripts desde el directorio del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria; el paquete pertenece al ambito de metodos de muestreo conformacional sobre modelos de estados de Markov, y no se ofrecen alternativas ni datos comparativos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- Licencia no disponible: no se declara licencia en el repositorio, por lo que el uso comercial o la redistribucion requieren contactar con el autor antes de cualquier explotacion.
- Los datos brutos de trayectorias MD no se distribuyen con el paquete; para reproducir los analisis de Aib9 y p53 hay que regenerarlos o prepararlos segun `INPUTS.tsv` y los metodos del articulo.
- El analisis de p53 requiere ficheros de caracteristicas y observables de bolsillo que no estan incluidos; solo se pueden reproducir las graficas y el analisis de preferencia de docking con los resultados guardados.
- La generacion de trayectorias de Muller-Brown y las simulaciones de Aib9 con OpenMM implican coste computacional y tiempo de ejecucion no triviales (250.000 pasos por trayectoria en el primer caso; aproximadamente 223 ns a 500 K en el segundo).
- El repositorio tiene un tamano de 0,0 GB y cero descargas y likes en el momento de la consulta, lo que indica un proyecto de investigacion reciente y sin validacion externa amplia.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque no son categorias aplicables a este tipo de software.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ChatterjeeLab/ScooBDoob
- Flujo OpenMM publicado para Aib9: https://github.com/shams-mehdi/aib9_openmm
- Articulo de Mehdi et al. (2022): https://doi.org/10.1021/acs.jctc.2c00058

# fusion-world-model/gru_10m_g-residual

## Resumen

gru_10m_g-residual es un modelo de mundo (world model) para plasmas de tokamak desarrollado por fusion-world-model, orientado a la prediccion de series temporales en el ambito de la fusion nuclear por confinamiento magnetico. Se trata de una red neuronal recurrente de tipo GRU con un presupuesto de parametros de 10 millones, disenada para actuar como emulador de la evolucion temporal de un plasma, complementada con un mecanismo de correccion. No es un modelo de lenguaje: su dominio es la fisica de plasmas y su salida son trayectorias temporales de magnitudes fisicas.

El modelo se enmarca en la receta (g) "emulator + correction", es decir, combina un emulador congelado con un modulo de correccion entrenado sobre datos experimentales de multiples fuentes publicas (FAIR-MAST, HDB5, PR08, entre otras). La configuracion elegida (`final.pt`) es la de indice 10 de las 25 configuraciones exploradas en la busqueda de hiperparametros, seleccionada segun la regla de seleccion documentada en `selection.json`.

Su relevancia radica en el contexto de la investigacion en fusion: los world models de plasmas permiten acelerar la simulacion y el control de reactores sin necesidad de ejecutar codigos de transporte costosos. El checkpoint del articulo esta etiquetado como `paper` (commit `4650ec6b216a4681ae63d538db47141fa76031c8`), lo que facilita la reproducibilidad de los resultados publicados. La licencia CC BY-SA 4.0 impone obligaciones de atribucion y compartir igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (red neuronal recurrente con compuertas), 2 capas, dropout 0.1, warmup de 4000 pasos |
| Parametros totales | 10 millones (presupuesto declarado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch nativo) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una GRU de dos capas con dropout de 0.1 y un warmup de 4000 pasos, con un presupuesto de 10 millones de parametros. El diseno corresponde al piloto ganador de la busqueda de arquitectura del proyecto. El modelo se entrena bajo la receta (g) "emulator + correction": un emulador congelado (`emulator.pt`) proporciona una prediccion base de la evolucion del plasma y el modelo GRU aprende una correccion sobre esa salida. Los checkpoints se guardan como ficheros PyTorch generados por el codigo de entrenamiento.

Los datos de entrenamiento proceden de multiples bases de datos publicas de fisica de plasmas: FAIR-MAST (UKAEA), HDB5 (International Global H-Mode Confinement Database), PR08 (ITPA), la Open Density Limit Database de Alcator C-Mod, la base de transiciones L-H de TCV, OpenSTEP (escenario SPP-001), SPARCPublic (Commonwealth Fusion Systems), las tablas de flujos QLKNN10D y QLKNN11D de QuaLiKiz, y descripciones de maquinas (ITER, MAST Upgrade, SPARC, STEP). No se especifica en la informacion disponible el numero total de tokens ni la composicion exacta del dataset, ni si se empleo RLHF o DPO (no aplicable en el sentido habitual al no ser un modelo linguistico).

## Capacidades

- Prediccion de series temporales de magnitudes fisicas de plasmas de tokamak.
- Emulacion de la evolucion temporal del plasma con correccion aprendida sobre un emulador congelado.
- Modelado de mundo (world model) para escenarios de confinamiento en reactores de fusion.
- Generalizacion a multiples maquinas y bases de datos de entrenamiento (ITER, MAST-U, SPARC, STEP, TCV, Alcator C-Mod).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingues: no aplicable.
- Capacidades especiales: integracion con emulador congelado y modulo de correccion.

## Casos de uso

- Simulacion acelerada de escenarios de plasma: el modelo sustituye total o parcialmente codigos de transporte costosos para predecir la evolucion temporal de un plasma en un tokamak, reduciendo el coste computacional de barridos parametricos.
- Control en tiempo real de reactores: al ser una GRU de solo 10M de parametros, su inferencia es ligera y puede integrarse en bucles de control que requieran predicciones rapidas del estado del plasma.
- Estudio de transiciones de confinamiento: entrenado con la base de transiciones L-H de TCV, puede emplearse para analizar y predecir el paso entre regimenes de confinamiento.
- Exploracion de escenarios para reactores futuros: las descripciones de ITER, SPARC y STEP en los datos permiten usar el modelo para evaluar escenarios operativos en maquinas en diseno.
- Validacion cruzada entre bases de datos: al haberse entrenado con HDB5, PR08 y FAIR-MAST, puede emplearse para comparar predicciones entre distintos conjuntos experimentales y detectar discrepancias.
- Investigacion reproducible: el checkpoint `paper` y los seeds alternativos (`seed_1.pt`, `seed_2.pt`) permiten reproducir resultados y estudiar la varianza entre semillas de entrenamiento.
- Generacion de datos sinteticos para aumento de dataset: las trayectorias predichas pueden servir como datos aumentados para entrenar otros modelos de menor coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 10M de parametros en precision completa el modelo ocupa del orden de decenas de MB, y el emulador congelado anade una carga adicional no cuantificada en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100 para la inferencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con suficiente memoria para el emulador y el resto del pipeline.
- Opciones de despliegue: al ser un checkpoint PyTorch nativo, se carga con PyTorch directamente; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de world models de plasmas en la informacion disponible.

## Limitaciones y advertencias

- Modelo de dominio especifico: no es un modelo de lenguaje y no debe emplearse para tareas de NLP, generacion de texto o codigo.
- Dependencia del emulador: el modelo carga `emulator.pt`; sin ese fichero congelado la inferencia no es posible tal como se entrena.
- Riesgo de extrapolacion: al entrenarse con bases de datos experimentales acotadas, las predicciones fuera del regimen cubierto pueden ser poco fiables.
- Licencia CC BY-SA 4.0: el uso comercial esta permitido pero impone atribucion y obligacion de compartir igual las obras derivadas; ademas, las fuentes de datos subyacentes tienen sus propias condiciones (algunas sin licencia formal, como PR08, o con requisitos de agradecimiento especifico, como SPARCPublic).
- Atribucion obligatoria: la model card exige citar multiples trabajos y servicios (FAIR-MAST, HDB5, PR08, QLKNN, entre otros) en cualquier uso derivado.
- Sin datos de benchmarks publicados: no es posible evaluar su rendimiento relativo frente a alternativas con la informacion disponible.
- Repositorio de bajo uso (16 descargas, 0 likes): no hay evidencia de validacion independiente por la comunidad.
- El nombre del repositorio cambio de significado el 17 de noviembre de 2026 (antes designaba un GRU de diseno inicial, ya retirado); verificar el commit y la etiqueta `paper` antes de usar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/fusion-world-model/gru_10m_g-residual
- Checkpoint del articulo (tag `paper`): commit `4650ec6b216a4681ae63d538db47141fa76031c8`
- FAIR-MAST (UKAEA): Jackson et al. 2025, IEEE Trans. Plasma Sci. 53, 2440 (doi:10.1109/TPS.2025.3583419); Jackson et al. 2024, SoftwareX 27, 101869 (doi:10.1016/j.softx.2024.101869)
- HDB5: Verdoolaege et al. 2021, Nucl. Fusion 61, 076006 (doi:10.1088/1741-4326/abdb91)
- PR08: Roach et al. 2008, Nucl. Fusion 48, 125001 (doi:10.1088/0029-5515/48/12/125001)
- Open Density Limit Database: https://github.com/MIT-PSFC/open_density_limit_database
- TCV L-H transition database: Zenodo doi:10.5281/zenodo.14996664; Labit et al., Plasma Phys. Control. Fusion (2025), doi:10.1088/1361-6587/adc8ce
- OpenSTEP: doi:10.14468/07jt-s540; Hudoba et al., Nucl. Fusion 64, 086055 (2024); Tholerus et al., Nucl. Fusion 64, 106030 (2024)
- SPARCPublic: Creely et al., J. Plasma Phys. 86, 865860502 (2020)
- QLKNN10D: Zenodo doi:10.5281/zenodo.3497066; QLKNN11D: Zenodo doi:10.5281/zenodo.8017522; van de Plassche et al., Phys. Plasmas 27, 022310 (2020), doi:10.1063/1.5134126
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

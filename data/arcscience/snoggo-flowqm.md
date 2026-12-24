# arcscience/Snoggo-FlowQM

## Resumen

Snöggo-FlowQM es un paquete de simulacion computacional y datos abiertos para el estudio de la resistencia a antihelminticos benzimidazol-2-carbamato en nematodos gastrointestinales de ganado y perros, centrado en mutaciones de los codones 134, 167, 198 y 200 de la beta-tubulina de tipo 1 del parasito (BEN-1). Lo desarrollan Danil Kotelnikov (Instituto de Investigacion Agraria, HSE; Instituto de Quimica Biomedica, Moscu) y Katerina Tatarinova (Instituto Frumkin de Quimica Fisica y Electroquimica, RAS). El repositorio no contiene pesos de una red neuronal generativa en el sentido habitual: aloja un motor de calculo de energias libres de union, pruebas formales en Lean 4, trayectorias de dinamica molecular, matrices MBAR y material de manuscrito.

El metodo combina simulaciones alquimicas esfericas de agua explicita de 25 A, quantum bookending con GFN2-xTB/ALPB y AIMNet2+ALPB, acoplamiento de protonacion mediante Wyman-Tanford, flujos normalizadores de Mobius toroidales (PocketFlow-TFEP) y simulaciones QM/MM hibridas r2SCAN/def2-SVP con PySCF sobre el ensamblado intacto de seis cadenas T2R-TTL (PDB 7OGN, hasta 244.699 atomos). Es relevante porque resuelve numericamente diferencias de afinidad de 1 a 20 kcal/mol donde el docking rigido las comprime en un intervalo de 1,4 kcal/mol, y porque publica todo el pipeline con licencia AGPL-3.0.

El repositorio ocupa 0,8 GB, se publico el 19 de diciembre de 2026 y se actualizo el 22 de diciembre de 2026. No es un modelo de lenguaje: no hay parametros, ventana de contexto ni capacidades de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es una red neuronal generativa: pipeline de dinamica molecular alquimica, QM/MM y flujos normalizadores de Mobius toroidales PocketFlow-TFEP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentacion y manuscrito) |
| Licencia | agpl-3.0 |
| Formato de pesos | no disponible (el repositorio contiene trayectorias, PDB, JSON, NPZ y codigo Python, no pesos de modelo) |

Datos adicionales del repositorio: tamano 0,8 GB; pipeline de Hugging Face no disponible; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No aplica el concepto de entrenamiento con tokens: el sistema es un protocolo de calculo de energia libre absoluta de union (ABFE) de cinco etapas con doble desacoplamiento de Boresch de 6 grados de libertad, acoplado a protonacion, sobre ventanas esfericas de agua explicita TIP3P de 25 A con replica exchange (HREX). El motor (`rail/flowqm/`) incluye el ensamblado manual de cofactor y microestados para las seis cadenas intactas de T2R-TTL, QM/MM con embedding electrostatico PySCF a nivel r2SCAN/def2-SVP y HREX con PME periodico (`whole_assembly_qmmm_hrex.py`), el ejecutor esferico de replicas multiples (`run_fused_100ns_multirep.py`) y modulos de flujos normalizadores toroidales de Mobius PocketFlow-TFEP con pruebas unitarias.

El apartado de demostracion formal (`rail/proofs/`) contiene 33 teoremas de truncacion termodinamica, contraejemplos y cotas con presupuesto fijo verificados en Lean 4.15.0. La produccion reportada en el resumen del autor incluye 1,44 microsegundos de dinamica esferica (42 x 20 ns y 6 x 100 ns) y simulaciones QM/MM sobre el ensamblado de 242.449 atomos, con calibracion de extremos por GFN2-xTB/ALPB y AIMNet2+ALPB.

## Capacidades

- Calculo de energias libres de union absolutas y relativas con doble desacoplamiento de Boresch y matrices MBAR, aplicables a series de mutantes de una misma proteina diana.
- Simulacion alquimica en esferas de agua explicita de 25 A, disenada para reducir el coste de evaluar agua masiva (mas del 90% de las evaluaciones de fuerza en solvatacion periodica).
- Quantum bookending con metodos semiempiricos (GFN2-xTB/ALPB) y de aprendizaje automatico (AIMNet2+ALPB) en los extremos de la ruta alquimica.
- Modelado de acoplamiento de protonacion mediante Wyman-Tanford, con asignacion de microestados y estados de protonacion alternativos (por ejemplo His266+ frente a HID266).
- Simulaciones QM/MM hibridas con embedding electrostatico sobre ensamblados proteicos grandes (hasta 244.699 atomos, seis cadenas).
- Dinamica molecular con HREX y PME periodico, generacion de ensamblados multimodelo PDB (50 fotogramas), medoides y series temporales JSON.
- Pruebas formales de propiedades termodinamicas en Lean 4.15.0.
- Renderizado molecular de alta calidad (Blender Cycles con Molecular Nodes, salidas 1080p y 720p) y scripts de figuras 2D con RDKit.
- No dispone de generacion de texto, razonamiento linguistico, codigo generico, vision, audio, tool calling ni capacidad de agentes.

## Casos de uso

- Prediccion de resistencia a bencimidazoles en parasitos veterinarios: el protocolo calcula penalizaciones de energia libre para Q134H, F167Y, E198A y E198L en BEN-1, permitiendo priorizar que alelos confieren resistencia clinicamente relevante en lugar de depender de docking rigido.
- Diseno de nuevos antihelminticos frente a mutantes resistentes: la misma infraestructura sirve para comparar afinidades de analogos frente a tubulina silvestre y mutada, con el ciclo de replica exchange ya validado sobre 204 piernas.
- Reproduccion y auditoria de resultados publicados: el repositorio incluye 51 puntos de control ABFE, matrices `u_kn` NPZ, resumenes termodinamicos y un registro SHA-256 (`ledger.jsonl`) que hacen verificable cada resultado del manuscrito.
- Docencia y formacion en energias libres computacionales: la combinacion de trayectorias, matrices MBAR, figuras y demostraciones en Lean 4 permite ilustrar la cadena completa desde la simulacion hasta la cota formal.
- Desarrollo de metodos: los modulos de flujos normalizadores PocketFlow-TFEP y los generadores de peliculas moleculares son reutilizables por grupos que quieran adaptar el pipeline a otras dianas o a otros conjuntos de mutantes.
- Analisis estructural de sitios de union inducidos por mutacion: los ensamblados PDB y series temporales permiten estudiar fenomenos como la formacion de una puerta de 2,64 A entre Tyr200 y Glu198- en F200Y, con ocupaciones cuantificadas al 69% y al 97%.
- Evaluacion de protocolos de QM/MM para farmacos veterinarios: los resultados de calibracion y las salidas de PySCF r2SCAN/def2-SVP sirven como banco de prueba para otros grupos que desarrollen metodos similares.

## Benchmarks y rendimiento

Resultados reportados en el resumen del repositorio:

| Metrica | Resultado |
|---|---|
| ABFE BEN-1-mebendazol (51 paquetes) | -8,86 +/- 1,98 kcal/mol (valor experimental: -8,03 kcal/mol) |
| Error medio en cuatro heterodimeros | 0,84 kcal/mol |
| RMSE en 18 referencias | 1,07 kcal/mol |
| Correlacion con 18 referencias | r = 0,82 |
| Q134H | +1,54 kcal/mol |
| F167Y | +3,96 kcal/mol |
| E198A | +21,43 kcal/mol |
| E198L | +21,19 kcal/mol |
| F200Y (puerta Tyr200-Glu198-) | +2,05 kcal/mol |
| Ocupacion de Leu194=O anclado por His266+ | 98% (frente a 18% con HID266) |
| Cobertura de dinamica esferica | 1,44 microsegundos (42 x 20 ns + 6 x 100 ns) |
| Piernas HREX evaluadas | 204 |

No hay comparaciones directas con MMLU, HumanEval ni GSM8K porque el modelo no es de lenguaje. La unica linea base citada es el docking rigido, que comprime los alelos en un intervalo de 1,4 kcal/mol.

## Requisitos de hardware

- El repositorio no declara requisitos de inferencia porque no contiene un modelo de pesos; el consumo depende de las simulaciones que se quieran ejecutar o analizar.
- El analisis de los datos publicados (matrices MBAR, JSON, trayectorias y PDB) se puede hacer en una estacion de trabajo con suficiente RAM para cargar los `.npz` y el espacio en disco correspondiente a los 0,8 GB del repositorio; no se especifica un minimo.
- Las simulaciones QM/MM sobre el ensamblado de 242.449 a 244.699 atomos con PySCF r2SCAN/def2-SVP requieren calculo de alto rendimiento; el autor indica que la produccion se cosecho en la nube, sin detallar el hardware.
- Las simulaciones esfericas alquimicas de 20 y 100 ns con replica exchange tambien se ejecutaron en infraestructura de nube; no se publican tiempos por GPU ni throughput.
- GPU recomendadas, encaje en GPU de consumo, soporte en vLLM, llama.cpp, Ollama o TGI, latencia y throughput: no disponibles, al no tratarse de un modelo de inferencia neuronal.

## Comparativa con modelos similares

No disponible: no se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (protocolos abiertos de energia libre alquimica con bookending cuantico y pruebas formales en Lean sobre resistencia a antihelminticos). El unico referente mencionado es el docking rigido como linea base, sin parametros, contexto ni licencia asociados.

## Limitaciones y advertencias

- No es un modelo generativo: no debe esperarse generacion de texto, razonamiento, codigo, vision ni uso como chatbot; cualquier evaluacion del tipo MMLU o HumanEval no aplica.
- La informacion disponible proviene del propio autor y de su model card: los resultados de la tabla de benchmarks no tienen verificacion independiente en el material consultado.
- El error reportado de -8,86 +/- 1,98 kcal/mol frente al valor experimental de -8,03 kcal/mol implica una incertidumbre de casi 2 kcal/mol, del mismo orden que algunas penalizaciones de resistencia evaluadas (Q134H, +1,54 kcal/mol), lo que exige cautela al discriminar mutantes cercanos al umbral de +1,8 kcal/mol.
- La validez de la asignacion de microestados de protonacion depende del modelo de campo de fuerzas y de la parametrizacion; estados alternativos con ocupacion minoritaria, como HID266 con un 18%, pueden afectar al resultado.
- El alcance declarado es la beta-tubulina BEN-1 de nematodos gastrointestinales y el mebendazol; la extrapolacion a otros farmacos, especies o dianas requiere recalibracion.
- El repositorio solo contiene documentacion en ingles y esta orientado a un caso concreto de farmacologia veterinaria.
- La licencia AGPL-3.0 impone obligaciones de copyleft sobre obras derivadas, incluida la distribucion del codigo y su disponibilidad en servicios de red; conviene revisarla antes de integrar el motor en productos o servicios propietarios.
- No se especifican requisitos de hardware ni tiempos de ejecucion para reproducir las simulaciones de mayor coste, lo que dificulta planificar su reejecucion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay una comunidad de uso o soporte documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arcscience/Snoggo-FlowQM
- Contacto del autor correspondiente: ddkotelnikov@edu.hse.ru (ORCID 0009-0003-5159-5796)
- Articulo, Supporting Information, figuras, peliculas y archivos LaTeX/ACS: incluidos en los directorios `rail/manuscript/`, `rail/figs/` y `rail/results/` del propio repositorio
- Codigo del motor, pruebas Lean 4 y libros de verificacion SHA-256: directorios `rail/flowqm/`, `rail/proofs/` y `ledger.jsonl` dentro del repositorio

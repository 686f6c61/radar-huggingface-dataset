# arcscience/Snoggo-FlowQM

## Resumen

Snöggo-FlowQM es un paquete de investigación computacional publicado por arcscience (autores Danil Kotelnikov y Katerina Tatarinova) que implementa un protocolo multiescala de energías libres de unión para estudiar la resistencia a antihelmínticos benzimidazol-2-carbamato en nematodos veterinarios. No es un modelo de lenguaje: es un motor de dinámica molecular y cálculos de energía libre que combina simulaciones alquímicas esféricas con agua explícita (25 Å), calibración cuántica de la cavidad de unión (GFN2-xTB/ALPB, AIMNet2+ALPB y PySCF r²SCAN-D4/def2-SVP/ddCOSMO), equilibrios de protonación acoplados (Wyman–Tanford) y flujos normalizantes Möbius toroidales (`PocketFlow-TFEP`).

El repositorio incluye el motor completo, 33 teoremas de truncamiento termodinámico verificados en Lean 4.15.0, matrices MBAR, trayectorias TIP3P, figuras renderizadas con Blender y el manuscrito. Su relevancia radica en que resuelve mutaciones puntuales en los codones 134, 167, 198 y 200 de la β-tubulina BEN-1 que el docking estático comprime en un margen de 1,4 kcal/mol, logrando separar Q134H (+1,54), F167Y (+3,96), E198A (+21,43) y E198L (+21,19 kcal/mol) con un RMSE de 1,07 kcal/mol en 18 aristas relativas (r = 0,82).

El tamaño del repositorio es de 0,2 GB, con 0 descargas y 0 likes en el momento de la consulta, y licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal generativa: motor de dinámica molecular alquímica esférica (HREX) con flujos normalizantes Möbius toroidales (`PocketFlow-TFEP`) y bookending cuántico (GFN2-xTB, AIMNet2, PySCF r²SCAN-D4) |
| Parametros totales | No disponible (no es un modelo de parámetros) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en |
| Licencia | AGPL-3.0-only |
| Formato de pesos | No disponible (repositorio de código, datos y trayectorias `.dcd`, matrices MBAR `.npz`, checkpoints JSON) |

## Arquitectura y entrenamiento

El protocolo Snöggo-FlowQM se estructura en varias etapas acopladas: (1) simulaciones alquímicas esféricas con agua explícita TIP3P en un radio de 25 Å, que reducen el coste de evaluaciones de fuerza respecto a cajas periódicas donde más del 90 % se dedica al agua masiva; (2) bookending cuántico de la cavidad de unión mediante GFN2-xTB/ALPB y AIMNet2+ALPB en los extremos, calibrado con PySCF r²SCAN-D4/def2-SVP/ddCOSMO; (3) acoplamiento de equilibrios de protonación con el formalismo de Wyman–Tanford; (4) doble desacoplamiento de Boresch de 6 grados de libertad con acoplamiento de protonación en cinco etapas; y (5) flujos normalizantes Möbius toroidales para la estimación de energía libre (`PocketFlow-TFEP`).

El trabajo se apoya en 360 ns de dinámica con disolvente explícito, 51 paquetes esféricos de Boresch ABFE, 204 piernas de replica-exchange y 18 trayectorias de 20,0 ns en TIP3P explícito. Los 33 teoremas de truncamiento termodinámico, contraejemplos y cotas de presupuesto fijo están verificados mecánicamente en Lean 4.15.0. No se trata de un modelo entrenado con datos de texto, sino de un protocolo físico con parámetros de campo de fuerza (AmberTools23 ff14SB, OpenFF Sage 2.1.0) y calibración cuántica.

## Capacidades

- Cálculo de energías libres de unión absolutas (ABFE) con doble desacoplamiento de Boresch de 6 grados de libertad.
- Simulaciones de dinámica molecular con disolvente explícito TIP3P en geometría esférica (25 Å) y cajas periódicas.
- Replica-exchange hamiltoniano (HREX) con matrices MBAR y estimación de incertidumbres.
- Bookending cuántico de la cavidad mediante GFN2-xTB/ALPB, AIMNet2+ALPB y PySCF r²SCAN-D4/def2-SVP/ddCOSMO.
- Modelado de equilibrios de protonación acoplados con el formalismo de Wyman–Tanford (por ejemplo, His266 doblemente protonado con 98 % de ocupación frente a 18 % para HID266 neutro).
- Flujos normalizantes Möbius toroidales (`PocketFlow-TFEP`) para estimación de energía libre.
- Verificación formal de cotas de truncamiento termodinámico en Lean 4.15.0 (33 teoremas).
- Renderizado estructural con Blender 5.2 Cycles y generación de figuras 2D con RDKit ACS-1996.
- Orquestación mediante el plano de control Snöggo Studio con enrutador de modelos y despacho remoto a GPU en la nube.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente.

## Casos de uso

- Predicción de resistencia a benzimidazoles en nematodos veterinarios: el protocolo separa las mutaciones Q134H (+1,54 kcal/mol), F167Y (+3,96), E198A (+21,43) y E198L (+21,19) en la β-tubulina BEN-1, lo que permite priorizar alelos resistentes frente a susceptibles en estudios de campo.
- Diseño y priorización de nuevos antihelmínticos: el cálculo de ABFE con doble desacoplamiento de Boresch permite estimar la afinidad de análogos de benzimidazol-2-carbamato antes de su síntesis, con un MAE de 0,84 kcal/mol en cuatro benchmarks de heterodímeros con carbonilo plano.
- Validación de docking molecular: al comprimir el docking estático las diferencias entre alelos en 1,4 kcal/mol, Snöggo-FlowQM sirve como referencia para recalibrar pipelines de cribado virtual en dianas con mutaciones puntuales.
- Estudio de mecanismos de protonación en cavidades enzimáticas: el acoplamiento Wyman–Tanford y el muestreo de microestados (por ejemplo, la red de puentes de hidrógeno Tyr200–Glu198⁻ con 69 % de ocupación condicionada) permite analizar cómo el pH modula la unión.
- Análisis de trayectorias de dinámica molecular en producción: el repositorio incluye 18 trayectorias `.dcd` de 20,0 ns y matrices MBAR listas para reanálisis con PyMBAR 4.0, útil para grupos que quieran reproducir o extender el protocolo.
- Formación y docencia en métodos de energía libre: los 33 teoremas en Lean 4.15.0 y las figuras vectoriales proporcionan material verificable para enseñar truncamiento termodinámico y doble desacoplamiento.
- Auditoría de reproducibilidad: el ledger SHA-256 (`ledger.jsonl`) y los manifiestos de verificación permiten comprobar la integridad de los datos publicados en flujos de trabajo de ciencia abierta.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| BEN-1–mebendazol ABFE (51 paquetes esféricos) | −8,86 ± 1,98 kcal/mol (experimental: −8,03 kcal/mol) |
| MAE en 4 benchmarks de heterodímeros con carbonilo plano | 0,84 kcal/mol |
| RMSE en 18 aristas relativas | 1,07 kcal/mol (r = 0,82) |
| Q134H | +1,54 kcal/mol |
| F167Y | +3,96 kcal/mol |
| E198A | +21,43 kcal/mol |
| E198L | +21,19 kcal/mol |
| Ocupación de His266⁺ doblemente protonado | 98 % (frente a 18 % para HID266 neutro) |
| Puente de hidrógeno Tyr200–Glu198⁻ en F200Y vacío | 2,64 Å, 69 % condicionado |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no es un modelo de inferencia neuronal); el coste es de cómputo de dinámica molecular y cálculos cuánticos.
- GPU recomendadas: el repositorio menciona despacho remoto a GPU en la nube mediante Snöggo Studio, sin especificar modelos concretos. Para las etapas de AIMNet2+ALPB sobre PyTorch 2.4 se requiere GPU con soporte CUDA; no se detallan VRAM mínimas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ejecución local con OpenMM 8.2, AmberTools23, OpenFF Sage 2.1.0, PyMBAR 4.0, RDKit 2026.09, `xtb` 6.7, AIMNet2 sobre PyTorch 2.4, PySCF 2.6, Lean 4.15.0 y Blender 5.2.1 con Molecular Nodes; orquestación con Snöggo Studio (plano de control, enrutador de modelos y despachador de GPU en la nube).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos o protocolos similares en la información disponible. El manuscrito referencia el docking estático (que comprime las diferencias entre alelos en 1,4 kcal/mol) y la dinámica molecular en caja periódica (que dedica más del 90 % de las evaluaciones de fuerza al agua masiva), pero no se proporcionan tablas comparativas con otros protocolos de energía libre como FEP estándar, TI o ABFE con Boresch convencional.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos en la model card; el protocolo está calibrado para β-tubulina de nematodos y análogos de benzimidazol-2-carbamato, por lo que su transferibilidad a otras dianas no está validada.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero los resultados dependen de la calidad de los parámetros de campo de fuerza (ff14SB, OpenFF Sage 2.1.0) y de la convergencia de las simulaciones.
- Limitaciones de contexto o idioma: el repositorio está documentado únicamente en inglés (`en`).
- Restricciones de licencia: AGPL-3.0-only. Cualquier uso derivado, incluido el despliegue en red, obliga a liberar el código fuente bajo la misma licencia; esto puede ser incompatible con pipelines propietarios en producción.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, con fecha de creación en 2026, lo que indica que no hay validación comunitaria independiente. Las dependencias cuánticas (`xtb`, PySCF, AIMNet2) y Lean 4.15.0 requieren un entorno reproducible complejo. El coste computacional (360 ns de dinámica explícita, 204 piernas de replica-exchange, 51 paquetes ABFE) es elevado y no se documentan tiempos de ejecución ni requisitos de GPU concretos.
- Los resultados de benchmark provienen del propio manuscrito de los autores y no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/arcscience/Snoggo-FlowQM
- RCSB Protein Data Bank (estructuras de referencia): 7OGN, 7ODN, 5CA1, 5EYP, 2LZM, 1BNI
- OpenMM: https://openmm.org
- PyMBAR: https://github.com/choderalab/pymbar
- RDKit: https://www.rdkit.org
- xtb: https://github.com/grimme-lab/xtb
- AIMNet2: https://github.com/isayevlab/AIMNet2
- PySCF: https://pyscf.org
- Lean 4: https://lean-lang.org
- Blender: https://www.blender.org
- Molecular Nodes: https://github.com/BradyAJohnston/MolecularNodes

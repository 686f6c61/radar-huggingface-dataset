# iatecoding/Mena-LAM-s

## Resumen

Mena-LAM-s es un potencial interatómico de aprendizaje automático (machine-learning force field, MLFF) de tipo O(3)-equivariante y multi-LoT, desarrollado por Francesco Viola como proyecto de estudiante independiente dentro del ecosistema Mena-Lab (v0.2.0). No es un modelo de lenguaje: es un modelo de química computacional que predice energías, fuerzas y propiedades de respuesta de sistemas moleculares y cristalinos, sustituyendo total o parcialmente cálculos DFT en simulaciones atomísticas.

El modelo es notablemente compacto: 8,67 millones de parámetros y 34,8 MB de pesos, ejecutándose en FP32 estricto IEEE. A pesar de su tamaño reducido, reporta cifras competitivas en benchmarks de química cuántica, incluyendo el primer puesto entre modelos publicados en el test PLF547 de interacción proteína-ligando frente a CCSD(T) (0,297 kcal/mol). Su velocidad alcanza 464.000 átomos/s en una RTX PRO 6000 y 29.800 átomos/s en una proteína de 8.192 átomos sobre un Apple M3 Max.

Es relevante ahora porque demuestra que un modelo de 8,67 M de parámetros puede cubrir múltiples niveles de teoría (multi-LoT: ωB97M-V, PBE, r²SCAN, RPBE, PBE-U) y dominios (moléculas, biomoléculas, cristales moleculares, catálisis), habilitando cálculos de espectroscopía IR/Raman y Hessianos completos en hardware de consumo. Su licencia CC BY 4.0 facilita el uso comercial con atribución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | O(3)-equivariant multi-LoT interatomic potential (MENA-LAM: Minimal Edge Node Centric) |
| Parametros totales | 8,67 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo atomístico; sin ventana de tokens) |
| Tipos de cuantizacion | No disponible (ejecución en FP32 estricto IEEE) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 (pesos); código Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`) + `config.json` |
| Tamaño en disco | 34,8 MB |
| Niveles de teoría (LoT) | ωB97M-V, PBE, r²SCAN, RPBE, PBE-U (seleccionables vía `lot`) |
| Precisión numérica | FP32 estricto IEEE |

## Arquitectura y entrenamiento

La arquitectura MENA-LAM (Minimal Edge Node Centric Architecture for Fast, Compact, Multi-LoT Atomistic Models) es un potencial interatómico equivariante bajo el grupo O(3), diseñado para ser compacto y rápido manteniendo precisión cercana a DFT. El calificativo "multi-LoT" indica que un único conjunto de pesos puede operar en varios niveles de teoría (ωB97M-V para moléculas, PBE y r²SCAN para materiales, RPBE y PBE-U para superficies y catálisis), lo que evita mantener un modelo separado por dominio. El diseño "edge node centric" sugiere un grafo de mensajes centrado en aristas, con agregación eficiente de vecinos.

Los datos de entrenamiento declarados son OMol25, MPtrj, sAlex, OMat24, MatPES (PBE y r²SCAN), OC20 y OC22. No se especifica en la información disponible el número exacto de tokens ni la composición porcentual del dataset, ni si se aplicó RLHF/DPO (conceptos no aplicables a este tipo de modelo). La innovación destacable es la inclusión de cabeceras de respuesta a campo eléctrico: cargas efectivas de Born, polarizabilidad (entrenada con respuesta a campo sin etiquetas) y dipolos, que habilitan espectroscopía IR y Raman y Hessianos completos a partir del modelo.

## Capacidades

- Predicción de energía y fuerzas atómicas para moléculas, biomoléculas y cristales moleculares.
- Soporte de periodicidad 3D con SPME (Smooth Particle Mesh Ewald) para cristales.
- Cálculo de frecuencias armónicas, ZPE y espectros IR y Raman.
- Búsqueda de conformeros 3D con pesos de Boltzmann y soporte de disolvente (p. ej. agua).
- Predicción de dipolos moleculares, cargas efectivas de Born y polarizabilidad.
- Interoperabilidad con ASE (Atomic Simulation Environment) mediante `calculator()`.
- Puente con ORCA para flujos ExtOpt / Opt (optimización y frecuencias combinadas).
- Selección de nivel de teoría en tiempo de inferencia (`lot="auto"`, `"omol_wb97mv"`, `"mp_pbe"`, `"matpes_r2scan"`, `"oc20_rpbe"`, `"oc22_pbeU"`).
- No soporta tool calling, agentes ni capacidades multilingües (no es un LLM).

## Casos de uso

- Cribado conformacional de fármacos: `mena conformers "smiles:..." --solvent water` genera conformeros 3D y pesos de Boltzmann para moléculas pequeñas, útil en pipelines de descubrimiento temprano donde la DFT resulta prohibitiva.
- Cálculo de espectros vibracionales: `mena vib aspirin.xyz` produce frecuencias armónicas, ZPE e IR/Raman de moléculas pequeñas en segundos, adecuado para asignación experimental rápida.
- Análisis de interacciones proteína-ligando: con 0,297 kcal/mol frente a CCSD(T) en PLF547, el modelo sirve para estimar energías de unión en bolsas de proteínas sin coste de métodos de onda.
- Simulación de cristales moleculares: con SPME y error de 1,40 kcal/mol en X23, permite relajaciones y cálculos de volumen celular en polimorfos farmacéuticos.
- Dinámica molecular de biomoléculas: 29.800 átomos/s en M3 Max sobre una proteína de 8.192 átomos hace viable MD de sistemas medianos en portátiles.
- Catálisis heterogénea: los niveles OC20 (RPBE) y OC22 (PBE-U) permiten estudiar adsorción y reacciones en superficies metálicas y óxidos.
- Optimización de geometrías asistida por ORCA: `mena extopt setup` integra el modelo como preoptimizador en flujos ExtOpt, reduciendo el número de pasos DFT.
- Cálculo de Hessianos completos: 22 s para un péptido de 212 átomos en M3 Max, útil para análisis de modos normales en sistemas biológicos pequeños.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OMol25 held-out (energía) | 1,64 kcal/mol |
| OMol25 held-out (fuerzas) | 0,34 kcal/mol/Å |
| PLF547 proteína-ligando vs CCSD(T) | 0,297 kcal/mol (#1 entre modelos publicados en ML-PEG) |
| TorsionNet500 | 0,205 kcal/mol (12.000 puntos en 10,8 s en M3 Max) |
| X23 cristales moleculares (SPME 3D) | 1,40 kcal/mol; 2,67 % Vol MAPE |
| Dipolo molecular (ωB97M-V/def2-TZVPD) | r = 0,9997; MAE 0,009 e·Å |
| Cargas efectivas de Born / IR (QVib) | r = 0,9993; MAE 0,0106 e |
| Polarizabilidad (respuesta a campo sin etiquetas) | α_iso r = 0,996 (~1 Å³ de offset) |
| Throughput máximo (RTX PRO 6000) | 464.000 átomos/s |
| Throughput proteína 8.192 átomos (M3 Max) | 29.800 átomos/s |
| Hessiano + IR péptido 212 átomos (M3 Max) | 22 s |

No se dispone de comparación numérica directa con otros MLFF en la información proporcionada, salvo la mención al primer puesto en PLF547.

## Requisitos de hardware

- Huella de memoria mínima: 34,8 MB de pesos en FP32, más overhead de grafo; cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: RTX PRO 6000 (464.000 átomos/s), Apple M3 Max (29.800 átomos/s en proteína), cualquier GPU NVIDIA CUDA o Apple Silicon MPS.
- Cabe en GPU consumer: sí, en cualquier RTX con soporte CUDA; también en CPU para sistemas pequeños.
- Opciones de despliegue: paquete `mena-lab` (pip desde GitHub), Web UI local (`mena webapp`), API Python/ASE, integración con ORCA.
- Latencia: 10,8 s para 12.000 puntos de TorsionNet500 en M3 Max; 22 s para Hessiano + IR de péptido de 212 átomos.
- No requiere vLLM, llama.cpp ni TGI (no es un LLM).

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mena-LAM-s | 8,67 M | Moléculas, biomoléculas, cristales, catálisis | CC BY 4.0 | Hugging Face + GitHub |
| Mena-LAM-6 | No disponible | Cristales periódicos, catálisis, cabeceras HOMO-LUMO/radical/Pauli | No disponible | Hugging Face |
| Otros MLFF (MACE, Orb, eSEN, etc.) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

La información proporcionada no incluye parámetros, contexto ni rendimiento de alternativas comparables, por lo que la comparativa cuantitativa con MACE, Orb u otros MLFF no está disponible. El único dato comparativo explícito es el primer puesto en PLF547 frente a modelos publicados en ML-PEG.

## Limitaciones y advertencias

- Modelo de química, no de lenguaje: no procesa texto, no tiene capacidades multilingües ni tool calling.
- Precisión limitada a los niveles de teoría de entrenamiento; no sustituye a CCSD(T) en sistemas fuertemente correlacionados.
- El offset de ~1 Å³ en polarizabilidad puede introducir sesgos sistemáticos en espectros Raman.
- Riesgo de extrapolación fuera de la distribución de OMol25, MPtrj, sAlex, OMat24, MatPES, OC20 y OC22 (p. ej. elementos poco representados o estados excitados).
- No se documentan sesgos de composición del dataset ni análisis de incertidumbre por elemento.
- El modelo es un proyecto personal de estudiante; no hay garantía de mantenimiento ni soporte a largo plazo.
- Licencia CC BY 4.0 exige atribución y cita del preprint y del repositorio en trabajos derivados; el código es Apache-2.0.
- Para cristales periódicos y cabeceras HOMO-LUMO/radical/Pauli, el autor recomienda Mena-LAM-6 en lugar de este modelo.
- No se especifican límites de tamaño de sistema ni comportamiento en dinámica a largo plazo (deriva energética).

## Enlaces

- Hugging Face: https://huggingface.co/iatecoding/Mena-LAM-s
- Modelo complementario Mena-LAM-6: https://huggingface.co/iatecoding/Mena-LAM-6
- Repositorio Mena-Lab: https://github.com/iatecoding/mena-lab
- Preprint ChemRxiv: https://chemrxiv.org/doi/full/10.26434/chemrxiv.15013103/v1
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

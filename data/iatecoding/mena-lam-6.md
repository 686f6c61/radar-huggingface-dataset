# iatecoding/Mena-LAM-6

## Resumen

Mena-LAM-6 es un potencial interatómico de aprendizaje automático (machine-learning interatomic potential, MLIP) desarrollado por Francesco Viola dentro del proyecto independiente Mena-Lab. No es un modelo de lenguaje: es una red neuronal equivariante O(3) que predice energías y fuerzas atómicas para simulaciones de dinámica molecular, relajaciones de estructura y cálculos atomísticos en materiales cristalinos, superficies, catalizadores, cristales moleculares y moléculas aisladas. Con solo 8,48 millones de parámetros y 34 MB de pesos, está diseñado para sustituir cálculos DFT en bucles de simulación donde el coste computacional es el cuello de botella.

El modelo destaca por su eficiencia: entrena desde cero en 48,5 horas de GPU y alcanza hasta 555.000 átomos por segundo en una RTX PRO 6000 (98.600 átomos/s en un Apple M3 Max), ejecutándose en FP32 estricto IEEE. Es el modelo por defecto para materiales periódicos y superficies de Mena-Lab v0.2.0, y cubre múltiples niveles de teoría (PBE, PBE+U, r²SCAN, RPBE, ωB97M-V) mediante un esquema multi-LoT que permite seleccionar la funcionalidad de referencia en tiempo de inferencia.

Su relevancia actual radica en la combinación de tamaño mínimo, velocidad alta y cobertura multi-LoT, lo que lo hace viable en hardware de consumo (incluido Apple Silicon) para tareas de cribado masivo de materiales, como demuestra la relajación por lotes de 256.963 cristales del WBM en menos de 5 minutos en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal equivariante O(3), arquitectura Minimal Edge Node Centric (MENA-LAM), multi-LoT |
| Parametros totales | 8,48 M (34,0 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo atomístico; el "contexto" es el entorno atómico local definido por el cutoff) |
| Tipos de cuantizacion | no disponible; el modelo se ejecuta en FP32 estricto IEEE |
| Idiomas soportados | no aplica (modelo de química computacional; no procesa lenguaje) |
| Licencia | pesos CC BY 4.0; código Apache-2.0 |
| Formato de pesos | PyTorch (`mena-lam6-v1.pt`) + `config.json` |

## Arquitectura y entrenamiento

Mena-LAM-6 implementa la arquitectura MENA-LAM (Minimal Edge Node Centric Architecture for Fast, Compact, Multi-LoT Atomistic Models), una red equivariante O(3) que descompone la energía total en componentes físicas interpretables: red de enlace (bonding network), Coulomb, polarización, dispersión D3, repulsión por solapamiento de nubes de Pauli e intercambio de espín. Esta descomposición es accesible mediante `mena sp ... --explain` y la aplicación web local. El modelo opera con un esquema multi-LoT que permite elegir el nivel de teoría en inferencia (`mp_pbe`, `mp_pbeU`, `omat_pbe`, `omat_pbeU`, `matpes_pbe`, `matpes_r2scan`, `oc20_rpbe`, `omc25_pbe`, `omol_wb97mv`, `spice_wb97md3`).

El entrenamiento se realizó desde cero en una única GPU durante 48,5 horas. Los datos de entrenamiento provienen de OMol25, SPICE 2, OMat24, MPtrj, sAlex, OMC25, OC20 y MatPES (PBE y r²SCAN). No se detalla en la información disponible el número exacto de tokens o configuraciones atómicas, la composición porcentual del dataset ni si se aplicaron fases de RLHF/DPO (no aplicables a este tipo de modelo). La innovación técnica principal es la reducción drástica de parámetros (8,48 M frente a modelos equivariantes típicos de decenas o cientos de millones) manteniendo precisión competitiva, junto con la ejecución en FP32 estricto IEEE que garantiza reproducibilidad numérica en dinámica molecular.

## Capacidades

- Predicción de energías y fuerzas atómicas para cristales, superficies, catalizadores, cristales moleculares y moléculas.
- Relajación de geometría y celda unidad (`mena relax structure.cif --lot ...`) con soporte de PBE, PBE+U, r²SCAN y RPBE.
- Simulaciones de dinámica molecular NVT (validado en DynaMat MD con 17 cristales × 80.000 pasos).
- Descomposición interpretable de energía: red de enlace, Coulomb, polarización, dispersión D3, repulsión Pauli y intercambio de espín.
- Predicción de gap HOMO-LUMO (tendencia fiable) y localización de radicales por electrones desapareados (cualitativo).
- Cargas parciales y mapas de solapamiento Pauli por átomo (cualitativo).
- Soporte de espín (`--spin 2`) para sistemas radicalarios.
- Integración con ASE mediante `calculator("lam6-v1", lot="auto")`.
- Interfaz de línea de comandos y aplicación web local (`mena webapp`).
- Ejecución en Apple Silicon MPS, NVIDIA CUDA y CPU.

## Casos de uso

- Cribado masivo de materiales: relajación por lotes de grandes bases de datos cristalinas (por ejemplo, los 256.963 cristales del WBM en 4 min 38 s en una RTX PRO 6000) para filtrar candidatos antes de DFT de alta fidelidad.
- Catálisis heterogénea: cálculo de energías de adsorción y relajación de superficies con el nivel de teoría `oc20_rpbe`, adecuado para estudiar reactividad en catalizadores metálicos y óxidos.
- Dinámica molecular de estabilidad térmica: simulación NVT de cristales a temperatura finita (validado en DynaMat MD) para evaluar estabilidad estructural y transiciones de fase.
- Estudio de cristales moleculares: predicción de energías de red y fuerzas con los niveles `omc25_pbe` y `omol_wb97mv`, útil en farmacéutica y ciencia de materiales orgánicos.
- Química de radicales y estados de espín: uso de `--spin` y descomposición de intercambio de espín para localizar electrones desapareados y analizar mecanismos radicalarios.
- Análisis interpretable de interacciones: la descomposición en Coulomb, Pauli, D3 y polarización permite atribuir contribuciones físicas a la estabilidad de una estructura, útil en docencia e investigación.
- Prototipado en portátil: con 98.600 átomos/s en un Apple M3 Max, permite iterar en simulaciones de tamaño medio sin acceso a clúster.
- Integración en pipelines de alto rendimiento: la API de ASE y la CLI permiten incorporar el modelo a flujos automatizados de generación y evaluación de estructuras.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Matbench Discovery (post-#418, PR #420) | CPS 0,897; F1 0,909; κ_SRME 0,182 (0/103 imag); RMSD AUC 0,789 |
| DynaMat MD (Matbench Discovery) | 43,6 min (17 cristales × 80k pasos NVT); 0,46 GB VRAM; #1 más rápido; CMDS 0,777 |
| WBM-257k relajación por lotes (GPU FIRE) | 4 min 38 s para 256.963 cristales en 1× RTX PRO 6000 |
| Throughput (32k Si, FP32 estricto) | 555.000 átomos/s (RTX PRO 6000, 0,35 GB VRAM); 98.600 átomos/s (Apple M3 Max) |
| Moléculas (OMol25 val) | Energía 2,00 kcal/mol; fuerzas 0,40 kcal/mol/Å |

## Requisitos de hardware

- VRAM estimada: 0,35 GB para 32.000 átomos de Si en RTX PRO 6000; 0,46 GB en DynaMat MD. El modelo en sí ocupa 34 MB.
- GPU recomendadas: RTX PRO 6000 (referencia de rendimiento máximo), cualquier GPU NVIDIA con CUDA; también funciona en Apple Silicon (MPS) y CPU.
- Cabe holgadamente en GPU de consumo: el peso del modelo (34 MB) y el consumo de VRAM medido (<0,5 GB) lo permiten en tarjetas con 4 GB o más; el límite práctico es el tamaño del sistema atómico simulado, no el modelo.
- Opciones de despliegue: paquete Mena-Lab (`pip install` desde GitHub), CLI `mena`, aplicación web local `mena webapp`, API de ASE. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 555.000 átomos/s en RTX PRO 6000; 98.600 átomos/s en Apple M3 Max; 4 min 38 s para 256.963 cristales en relajación por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Notas |
|---|---|---|---|---|
| Mena-LAM-6 | 8,48 M | Equivariante O(3), multi-LoT | CC BY 4.0 (pesos) | 555k átomos/s; CPS 0,897 en Matbench Discovery |
| Mena-LAM-s | no disponible | Molecular (OMol25/PLF547, IR/Raman, conformeros) | no disponible | Modelo hermano del mismo autor, orientado a moléculas |
| Otros MLIP equivariantes (MACE, SevenNet, etc.) | no disponible en la información proporcionada | no disponible | no disponible | No se aportan datos comparativos en la información disponible |

No se dispone en la información proporcionada de una comparativa numérica con alternativas de la misma categoría (MACE, CHGNet, M3GNet, SevenNet). Los datos de Matbench Discovery (CPS 0,897) permiten contextualizar el modelo frente a la literatura, pero no se incluyen aquí cifras de los competidores porque no están en la fuente.

## Limitaciones y advertencias

- Modelo de química computacional: no procesa lenguaje, no tiene capacidades conversacionales ni de generación de texto.
- Precisión molecular limitada: errores de 2,00 kcal/mol en energía y 0,40 kcal/mol/Å en fuerzas en OMol25 val; para moléculas se recomienda el modelo hermano Mena-LAM-s, con menores errores en OMol25/PLF547.
- Predicciones cualitativas: gap HOMO-LUMO es solo tendencia fiable; localización de radicales, repulsión Pauli y cargas parciales son cualitativas, no cuantitativas.
- Cobertura multi-LoT dependiente de los datos: el rendimiento fuera de los niveles de teoría y dominios cubiertos (OMol25, SPICE 2, OMat24, MPtrj, sAlex, OMC25, OC20, MatPES) no está garantizado.
- Licencia CC BY 4.0 en pesos: permite uso comercial con atribución; el código es Apache-2.0. Es necesario citar el preprint y Mena-Lab.
- Proyecto individual: desarrollado por un único autor con recursos personales; no hay garantía de soporte a largo plazo ni de mantenimiento continuo.
- Sin datos publicados sobre sesgos (no aplica en el sentido de sesgos sociales) ni sobre robustez frente a configuraciones atómicas extremas (altas presiones, temperaturas fuera del régimen de entrenamiento).
- El repositorio de Hugging Face tiene 0,0 GB reportados y 23 descargas, lo que sugiere un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iatecoding/Mena-LAM-6
- Modelo hermano Mena-LAM-s: https://huggingface.co/iatecoding/Mena-LAM-s
- Repositorio Mena-Lab: https://github.com/iatecoding/mena-lab
- Preprint Mena-LAM (ChemRxiv): https://chemrxiv.org/doi/full/10.26434/chemrxiv.15013103/v1
- Predicciones Matbench Discovery: https://huggingface.co/datasets/iatecoding/mena-lam-6-matbench-discovery
- PR de Matbench Discovery #420: https://github.com/janosh/matbench-discovery/pull/420
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

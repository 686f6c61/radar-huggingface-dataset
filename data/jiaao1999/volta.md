# Jiaao1999/VOLTA

## Resumen
VOLTA v0.5.1 es una suite de potenciales interatomicos de aprendizaje automatico (MLIP) orientada a simulacion atomistica y dinamica molecular, publicada por Jiaao Wang (usuario Jiaao1999) en Hugging Face. El repositorio agrupa cinco checkpoints preentrenados de entre 3,55 M y 49,63 M de parametros que combinan dos motores diferenciados: UltraFast (extension C++/CUDA con soporte de LAMMPS Kokkos, sin dependencia de PyTorch en inferencia) y UniPhys (arquitectura equivariana O(3) denominada VeraEqN, implementada con kernels Triton fusionados).

El problema que resuelve es el calculo de energias, fuerzas y tensiones de sistemas moleculares y solidos inorganicos con precision cercana a la metodologia de referencia (r2SCAN, niveles cuanticos), pero a un coste computacional sensiblemente menor que la DFT. La relevancia actual radica en su ambito de cobertura: el checkpoint MatPES-r2SCAN cubre 89 elementos con cargas DDEC6, tensiones y cuantificacion de incertidumbre LLPR, mientras que modelos como OAM anaden cristales con momento angular L <= 6 y fonones por Hessiano.

Los modelos emplean un cutoff de 6,0 a 6,5 A y pesos almacenados en formato `.pt` (diccionario plano de tensores, compatible con `weights_only=True`) y `.vfp`. El repositorio ocupa aproximadamente 0,8 GB. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales equivariantes O(3) (VeraEqN, backbone de los modelos UniPhys) y red UltraFastModel (backbone de los modelos UltraFast) |
| Parametros totales | 3,55 M (UltraFast-NEP89); 18,45 M (UltraFast-OMol25-100M); 22,14 M (UniPhys-OMol25-100M); 25,26 M (UniPhys-MatPES-r2SCAN); 49,63 M (UniPhys-OAM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; cutoff de interaccion de 6,0 A (NEP89, OMol25, MatPES) y 6,5 A (OAM) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (se menciona soporte de `precision="bf16+tf32"` en inferencia) |
| Idiomas soportados | No aplica (modelo de dominio cientifico, no linguistico) |
| Licencia | MIT (Copyright (c) 2026 Jiaao Wang) |
| Formato de pesos | `.pt` (diccionario plano de tensores, seguro con `weights_only=True`) y `.vfp` |

## Arquitectura y entrenamiento
La suite VOLTA se divide en dos motores. UltraFast emplea un backbone `UltraFastModel` con extension nativa C++/CUDA (`libvolta_ultrafast.so`) e integracion LAMMPS Kokkos, con fuerzas analiticas de coste cero de atomos, electrostatica cuFFT-PME/LES nativa, correccion ZBL para repulsion a corto alcance y cuantificacion de incertidumbre mediante LLPR. UniPhys emplea la arquitectura `VeraEqN`, descrita como estrictamente equivariante O(3) con multipolos cartesianos sin uso de memoria HBM por arista, kernels Triton fusionados y soporte de derivadas analiticas de segundo y tercer orden (`FC2`/`FC3`), lo que habilita fonones por Hessiano. El modulo fisico `Safe-VRS-Polar` incorpora carga, espin y polarizacion.

No se detalla en la informacion disponible el numero de tokens o configuraciones de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF/DPO (procedimiento no habitual en modelos de potenciales interatomicos). Los modelos NEP89 son de "4-fidelidad plegada", con ficheros `.vfp` asociados a niveles VASP-PAW, ABACUS-LCAO, SPICE-hibrido y agua reactiva. MatPES-r2SCAN se entrenaria sobre el conjunto `MatPES-r2SCAN v2025.3` (segun los splits reportados). Las etiquetas de razonamiento tipo think no aparecen; el modelo no es linguistico.

## Capacidades
- Prediccion de energia potencial, fuerzas atomicas y tensiones (stress) para sistemas moleculares y solidos inorganicos.
- Cobertura de hasta 89 elementos quimicos en los modelos NEP89 y MatPES-r2SCAN.
- Cuantificacion de incertidumbre mediante LLPR (salida `llpr_energy_std_per_atom`).
- Cargas DDEC6 en MatPES-r2SCAN y cargas NBO en modelos OMol25, con manejo de espin.
- Correccion ZBL para repulsion de corto alcance en todos los modelos.
- Derivadas analiticas de segundo y tercer orden en UniPhys (Hessianos `FC2`, tensores de tercer orden `FC3`), habilitando calculos fononicos.
- Momento angular hasta L <= 6 en OAM para estructuras cristalinas.
- Integracion con ASE mediante `VoltaCalculator` y acoplamiento directo a LAMMPS Kokkos mediante UltraFast.
- Motor de inferencia sin PyTorch en la ruta UltraFast (C++/CUDA nativo).

## Casos de uso
- Simulacion de dinamica molecular con LAMMPS Kokkos: el motor UltraFast permite sustituir funciones de potencial clasicas por un MLIP con correccion ZBL y cuantificacion LLPR en simulaciones de gran escala, integrandose en el flujo estandar de LAMMPS.
- Cribado masivo de estructuras cristalinas inorganicas: MatPES-r2SCAN, con 89 elementos y cutoff 6,0 A, puede relajar y evaluar energias, fuerza y tensiones por atomo en Miles de configuraciones para filtrar candidatos antes de DFT.
- Prediccion de cargas parciales DDEC6 y NBO: util para estudiar transferencia de carga en materiales funcionales (catalisis heterogenea, baterias) sin coste DFT por configuracion.
- Calculo de propiedades fononicas: el soporte de derivadas analiticas `FC2`/`FC3` en UniPhys (especialmente OAM, con L <= 6 y cutoff 6,5 A) permite obtener matrices de constantes de fuerza y estimar modos vibracionales en cristales.
- Simulacion de sistemas moleculares con manejo de espin y carga: `Volta-UniPhys-OMol25-100M` y `Volta-UltraFast-OMol25-100M` pueden calcular energias de moleculas aisladas (por ejemplo, agua) con carga y estado de espin definidos, empleables en estudios conformacionales o energeticos de complejos metalicos.
- Estudio de agua reactiva y sistemas acuosos: el fichero `t3_water_reactive.vfp` de NEP89 apunta a simulacion de disolucion acuosa y superficies solido-agua en las que estan implicados procesos de protonacion y ruptura de enlaces.
- Anticipacion de fallos en simulaciones: el indicador LLPR (`resultado["llpr_energy_std_per_atom"]`) permite detectar configuraciones fuera del dominio de entrenamiento antes de consumir simulaciones largas, evitando extrapolaciones no fisicas.

## Benchmarks y rendimiento

Unico benchmark reportado en la informacion proporcionada, correspondiente a `Volta-UniPhys-MatPES-r2SCAN` sobre el conjunto `MatPES-r2SCAN v2025.3` (89 elementos):

| Split | Frames | Energia MAE (meV/atomo) | Fuerza MAE (meV/A) | Stress MAE (meV/A^3) / (GPa) | Carga DDEC6 MAE (e) |
|---|---|---|---|---|---|
| `val` (cleaned) | 18.926 | 23,36 | 117,42 | 4,182 / 0,670 | 0,0430 |
| `test` (cleaned, SWA) | 18.930 | 23,30 | 117,81 | 4,211 / 0,675 | 0,0432 |
| `test` (raw official) | 18.952 | 24,82 | 122,65 | 4,439 / 0,711 | 0,0432 |

Para el resto de modelos de la familia (UltraFast-OMol25-100M, UltraFast-NEP89, UniPhys-OMol25-100M, UniPhys-OAM) no se han publicado resultados numericos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, los modelos de 3,55-49,63 M de parametros ocupan decenas de MB en punto flotante (unos 100-200 MB en fp32 para los mayores), pero no hay medidas oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. La ruta UltraFast requiere CUDA (extension `libvolta_ultrafast.so`), y UniPhys emplea Triton, por lo que ambos motores dependen de GPU NVIDIA. No se indica compatibilidad con CPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion. Por el tamano del modelo, teoricamente asequible en RTX 4090/3090, pero los requisitos de memoria reales (cutoff 6,5 A, derivadas por atomo y expansion de multipolos) no se han detallado.
- Opciones de despliegue: integracion ASE mediante `VoltaCalculator` (Python); extension nativa compilada `libvolta_ultrafast.so` con interfaz LAMMPS Kokkos; kernels Triton para UniPhys; se menciona un modo de inferencia rapido v0.5.1 con `precision="bf16+tf32"` y `compile=True`. No se menciona soporte de vLLM, llama.cpp ni Ollama (no procede en un MLIP).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se proporcionan benchmarks de modelos comparables en la informacion disponible. Como referencias de categoria que el propio autor declara como inspiracion o sustrato de datos, pueden citarse:

| Modelo | Categoria | Datos disponibles en esta ficha | Contexto/cutoff | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VOLTA v0.5.1 (esta ficha) | MLIP multiplataforma (UltraFast + UniPhys) | 5 checkpoints, 3,55-49,63 M, MAE segun tabla anterior | 6,0-6,5 A | MIT | Hugging Face (repo `Jiaao1999/VOLTA`) |
| NEP / runner de MatPES | Potencial de red neuronal | No disponible | No disponible | No disponible | No disponible |
| MACE-MP / MACE-OMol | MLIP equivariante | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos numericos; cualquier cifra fuera de la tabla de benchmarks anterior no es aportada por la fuente.

## Limitaciones y advertencias
- Dominio estricto: es un modelo de potenciales interatomicos, no un modelo de lenguaje; no sirve para tareas de texto, codigo o dialogos.
- Proveedor unico y proyecto reciente: autor individual, repositorio con 0 descargas y 0 likes, creado en diciembre de 2026; no consta soporte corporativo ni hoja de ruta publica.
- Cobertura quimica limitada: NEP89 y MatPES cubren 89 elementos, pero el cutoff (6,0 A) restringe interacciones de largo alcance (adsorcion, interfases, electrostatica de largo rango se trata via PME/LES solo en UltraFast).
- Riesgo de extrapolacion: no se reporta error fuera del dominio de entrenamiento; el LLPR (unicamente en modelos UltraFast y MatPES) ayuda a detectarlo, pero no esta activado por defecto en todos.
- Requisitos de GPU no documentados: aunque el tamano de los pesos es pequeno, la memoria efectiva por sistema (numero de atomos, expansion de multipolos, derivadas analiticas) no se cuantifica.
- Formato de pesos propietario `.vfp`: exige usar la libreria `volta` del autor; el `.pt` se describe como dict plano pero el esquema no esta especificado de forma publica.
- Sin idiomas y sin benchmark fuera de MatPES-r2SCAN: las cifras de precision de los modelos moleculares (OMol25) y de NEP89 no estan publicadas.
- Licencia MIT con Copyright (c) 2026 Jiaao Wang: uso comercial permitido en principio, pero conviene revisar el fichero LICENSE exacto del repositorio antes de integrarlo en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Jiaao1999/VOLTA
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion proporcionada.

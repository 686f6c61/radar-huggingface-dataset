# Jiaao1999/VOLTA

## Resumen

VOLTA v0.5.1 es un conjunto de pesos preentrenados para potenciales interatómicos de aprendizaje automático (MLIP, por sus siglas en inglés) orientado a simulación molecular y de materiales. Lo publica el autor Jiaao Wang bajo el identificador `Jiaao1999`, y su repositorio en Hugging Face ocupa 0,7 GB. No es un modelo de lenguaje: es un motor de prediccion de energias y fuerzas atomicas que se integra con ASE y LAMMPS.

El paquete combina dos motores de inferencia. `UltraFast` (`volta.ultrafast`) es un motor en C++/CUDA sin dependencia de PyTorch en tiempo de ejecucion (`libvolta_ultrafast.so`), con soporte para LAMMPS Kokkos, fuerzas analiticas sin atomos fantasma, electrostatica cuFFT-PME/LES nativa y cuantificacion de incertidumbre LLPR. `UniPhys` (`volta.uniphys`) implementa una arquitectura cartesiana de multipolos estrictamente equivariante bajo O(3) sin aristas en HBM (`VeraEqN`), con kernels Triton fusionados, fisica de carga, espin y polarizacion (`Safe-VRS-Polar`) y derivadas analiticas de segundo y tercer orden (FC2/FC3).

La relevancia actual del modelo radica en que ofrece potenciales preentrenados con cobertura quimica amplia (hasta 89 elementos en la variante NEP89), incertidumbre calibrada y derivadas de alto orden, lo que permite simulaciones de dinamica molecular, calculo de fonones y propiedades termodinamicas con coste computacional reducido frente a metodos de primeros principios. La licencia MIT facilita su adopcion tanto en investigacion como en entornos industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales equivariantes (VeraEqN, O(3)-equivariante cartesiana de multipolos) y UltraFastModel (motor C++/CUDA con electrostatica PME/LES) |
| Parametros totales | Entre 3,55 M y 49,63 M segun variante (ver tabla de lineup) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el cutoff de interaccion es de 6,0 a 6,5 A) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en `model.pt` y `model.vfp`; se menciona inferencia en `bf16+tf32` para UniPhys) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT (`Copyright (c) 2026 Jiaao Wang`) |
| Formato de pesos | `model.pt` (diccionario plano de tensores, compatible con `weights_only=True`) y `model.vfp` (formato propio de VOLTA) |

Variantes preentrenadas incluidas en el repositorio:

| Nombre | Motor | Backbone | Parametros | Cutoff | Fisica principal |
|---|---|---|---|---|---|
| Volta-UltraFast-OMol25-100M | ultrafast | UltraFastModel | 18,45 M | 6,0 A | LES+PME, carga/espin, cabeza NBO, ZBL, LLPR |
| Volta-UltraFast-NEP89 | ultrafast | UltraFastModel | 3,55 M | 6,0 A | 89 elementos, 4 fidelidades plegadas, tension, ZBL, LLPR |
| Volta-UniPhys-OMol25-100M | uniphys | VeraEqN | 22,14 M | 6,0 A | Safe-VRS-Polar, espin/carga, NBO, ZBL, LLPR |
| Volta-UniPhys-OAM | uniphys | VeraEqN | 49,63 M | 6,5 A | Cristal L<=6, tension, Hessian phonon PFT, ZBL |

## Arquitectura y entrenamiento

VOLTA v0.5.1 agrupa dos familias de arquitecturas. `UltraFastModel` es un motor de inferencia escrito en C++/CUDA que se distribuye como biblioteca compartida (`libvolta_ultrafast.so`) y como modulo Kokkos para LAMMPS. Incluye fuerzas analiticas que evitan atomos fantasma, electrostatica cuFFT-PME/LES nativa y cuantificacion de incertidumbre LLPR. La variante NEP89 pliega cuatro fidelidades de datos (VASP PAW, ABACUS LCAO, SPICE hibrido y agua reactiva) en un unico checkpoint de 3,55 M de parametros que cubre 89 elementos.

`VeraEqN` es una arquitectura cartesiana de multipolos estrictamente equivariante bajo el grupo O(3), disenada para eliminar el cuello de botella de memoria HBM asociado a las aristas en grafos de atomos. Incorpora kernels Triton fusionados, el esquema fisico `Safe-VRS-Polar` para carga, espin y polarizacion, y derivadas analiticas de segundo y tercer orden (FC2 y FC3), lo que habilita el calculo directo de constantes elasticas, fonones y propiedades no armonicas sin diferenciacion automatica. La variante OAM amplia el cutoff a 6,5 A y soporta momento angular orbital L<=6 para cristales inorganicos.

No se dispone en la informacion proporcionada del numero de tokens o estructuras de entrenamiento, la composicion detallada de los datasets ni si se emplearon tecnicas de ajuste fino como RLHF o DPO (no aplicables a este tipo de modelo). Los checkpoints `.pt` se almacenan como diccionarios planos de tensores y los tamanos exactos junto con sus sumas SHA256 figuran en `manifest.json`.

## Capacidades

- Prediccion de energia potencial y fuerzas atomicas para moleculas y cristales inorganicos.
- Electrostatica de largo alcance mediante PME y LES con cargas y espines.
- Cuantificacion de incertidumbre por LLPR en las variantes UltraFast y UniPhys-OMol25-100M.
- Derivadas analiticas de segundo y tercer orden (FC2/FC3) para constantes elasticas, fonones y propiedades no armonicas en UniPhys.
- Soporte de potencial repulsivo ZBL para evitar colisiones a corta distancia.
- Cobertura de hasta 89 elementos en la variante NEP89 con cuatro niveles de fidelidad plegados.
- Integracion con ASE mediante `VoltaCalculator` y con LAMMPS a traves del modulo Kokkos.
- Inferencia acelerada en UniPhys con `precision="bf16+tf32"` y `compile=True`.
- Descarga y verificacion SHA256 automatica de pesos al primer uso.

## Casos de uso

- Simulacion de dinamica molecular de moleculas organicas: la variante `Volta-UltraFast-OMol25-100M` calcula energias y fuerzas con electrostatica PME/LES y cargas/espines explicitos, adecuada para trayectorias de moleculas pequenas y medianas con cutoff de 6,0 A.
- Estudios de materiales inorganicos y cristales: `Volta-UniPhys-OAM` con cutoff de 6,5 A y soporte de momento angular L<=6 permite relajar estructuras cristalinas y calcular tensiones con precision.
- Calculo de fonones y propiedades termodinamicas: las derivadas analiticas FC2/FC3 de `VeraEqN` habilitan el calculo directo de matrices de constantes de fuerza y Hessianos de fonon sin diferenciacion automatica, reduciendo coste y ruido numerico.
- Simulaciones a gran escala en LAMMPS: el motor `UltraFast` con Kokkos y `libvolta_ultrafast.so` permite ejecutar dinamica molecular clasica en clusters HPC sin dependencia de PyTorch en tiempo de ejecucion.
- Cribado de compuestos con 89 elementos: `Volta-UltraFast-NEP89` con 3,55 M de parametros y cuatro fidelidades plegadas sirve para explorar espacios quimicos amplios con coste de inferencia bajo.
- Cuantificacion de incertidumbre en produccion: LLPR permite filtrar configuraciones fuera de la distribucion de entrenamiento antes de lanzar calculos costosos de DFT.
- Integracion en flujos ASE: `VoltaCalculator` expone la API estandar de ASE (`get_potential_energy`, `get_forces`), lo que facilita su insercion en pipelines existentes de simulacion y optimizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los modelos tienen entre 3,55 M y 49,63 M de parametros, por lo que el peso en memoria es muy reducido (decenas o centenares de MB segun variante y precision).
- GPU recomendadas: no disponible; el motor `UltraFast` requiere CUDA y aprovecha cuFFT-PME, y `UniPhys` usa kernels Triton y `bf16+tf32`, lo que implica GPU NVIDIA con soporte de Tensor Cores para el modo acelerado.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de parametros, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: ASE (`VoltaCalculator`), LAMMPS con Kokkos, biblioteca `libvolta_ultrafast.so` y CLI `python -m volta --download --verify`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cutoff / contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VOLTA v0.5.1 (UltraFast/UniPhys) | 3,55 M - 49,63 M | 6,0 - 6,5 A | MIT | Hugging Face (`Jiaao1999/VOLTA`) |
| Alternativas MLIP comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (potenciales interatomicos de aprendizaje automatico equivariantes) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; su uso esta restringido a simulacion atomica y de materiales.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que el rendimiento frente a metodos de referencia (DFT, otros MLIP) no esta verificado en esta ficha.
- La cobertura quimica varia por variante: NEP89 cubre 89 elementos, mientras que las variantes OMol25 estan orientadas a moleculas organicas y OAM a cristales inorganicos.
- El cutoff de interaccion (6,0-6,5 A) limita la captura de interacciones de largo alcance mas alla de lo que aportan los esquemas PME/LES.
- La variante `UltraFast` requiere CUDA y una biblioteca nativa (`libvolta_ultrafast.so`), lo que condiciona el despliegue a entornos con GPU NVIDIA y toolchain compatible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria publica.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias explicitas sobre exactitud fisica ni soporte.
- Los checkpoints `.pt` deben cargarse con `weights_only=True` por seguridad; el manifiesto `manifest.json` contiene los SHA256 para verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/Jiaao1999/VOLTA
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.

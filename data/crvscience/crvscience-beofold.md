# crvscience/crvscience-beofold

## Resumen

BeoFold es una plataforma de simulación de dinámica molecular y plegamiento de proteínas escrita íntegramente en Rust, distribuida bajo licencia GPL-3.0-or-later según su model card. No se trata de un modelo de lenguaje ni de una red neuronal: es un motor de cálculo científico que combina un campo de fuerzas atomístico de disolvente implícito, integración estocástica tipo Langevin y análisis cinético mediante modelos de estados de Markov (MSM). Su objetivo es ejecutar plegamiento de proteínas y análisis de paisajes de energía libre sobre clústeres Beowulf domésticos heterogéneos (Windows y Linux).

El proyecto se organiza como un workspace de crates de Rust: `fold-physics` (campo de fuerzas y dinámica), `fold-proto` (protocolo de coordinación), `fold-storage` (almacenamiento ACID con replicación Raft), `fold-node` (nodo de cómputo), `fold-sync` (servidor web de sincronización), `fold-gui` (estación de supervisión de escritorio) y `fold-msm` (motor de análisis cinético). La versión documentada es la v1.4.0.

Es relevante para investigadores que necesiten montar infraestructura de plegamiento distribuida de bajo coste con verificación criptográfica de unidades de trabajo y federación WAN entre clústeres. La información pública disponible es limitada: el repositorio de Hugging Face no incluye pipeline, licencia declarada en metadatos ni idiomas, y no se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de dinámica molecular en Rust con campo de fuerzas atomístico/united-atom de disolvente implícito; no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0-or-later (según model card); no declarada en metadatos de Hugging Face |
| Formato de pesos | no disponible (no aplica; exporta conformaciones `.pdb`) |

## Arquitectura y entrenamiento

El núcleo físico (`fold-physics`) implementa un campo de fuerzas de disolvente implícito que combina enlaces covalentes y ángulos de valencia armónicos, torsiones de Blondel-Karplus libres de singularidades, potencial 12-6 de Lennard-Jones con desplazamiento de fuerza C^1, electrostática de Born generalizada con apantallamiento de Still (1990) usando radios de Born efectivos por átomo, y solvatación EEF1 de Lazaridis-Karplus con gaussianas con signo. El cálculo de interacciones no enlazadas se paraleliza con `rayon` sobre rejillas de vecinos 3D en orden Z de Morton y con shaders WGSL de `wgpu`, con paridad CPU/GPU declarada por debajo de 1e-4.

El muestreo usa integración de Langevin simétrica BAOAB (Leimkuhler-Matthews) combinada con intercambio de réplicas multiplexado (MREMD), con guardas frente a temperaturas no positivas o no finitas y resecuenciado canónico de velocidades de Sugita-Okamoto al aceptar intercambios. El análisis cinético (`fold-msm`) emplea agrupamiento k-medoides sobre RMSD de C-alfa con cuaterniones Horn/Kabsch, poda ergódica por componentes fuertemente conexas de Tarjan, estimación de máxima verosimilitud reversible con balance detallado de Prinz-Noé, descomposición propia de Jacobi cíclica, teoría de caminos de transición y coarse-graining PCCA+ de Röblitz-Weber, con superficies PMF 40x40 por KDE adaptativo y contornos isoenergéticos de 1, 2 y 3 kcal/mol.

No hay datos de entrenamiento en el sentido de machine learning: no se reportan tokens, datasets ni fases de RLHF/DPO. La "validación" se basa en cuatro puertas de verificación biofísica y comprobaciones canario deterministas de 20 pasos.

## Capacidades

- Dinámica molecular con campo de fuerzas de disolvente implícito sobre estructuras PDB/mmCIF.
- Plegamiento de proteínas mediante muestreo MREMD con integración BAOAB.
- Análisis cinético MSM: agrupamiento, poda ergódica, MLE reversible, PCCA+ y teoría de caminos de transición.
- Generación de paisajes de energía libre (RMSD, radio de giro) con contornos isoenergéticos.
- Exportación de macroestados representativos en formato `.pdb` y de superficies en SVG, CSV y JSON.
- Descubrimiento automático de nodos en LAN vía mDNS (`_beofold._udp.local.`) y fallback unicast en /24.
- Elección de líder Raft y consenso entre clústeres con quórum configurable (1 o 2).
- Transporte TLS 1.3 con `quinn` y `rustls`; firmas ed25519 de unidades de trabajo y peticiones HTTP.
- Almacenamiento ACID con `redb` y blobs direccionados por contenido con compresión lz4.
- Servidor web dual (daemon `axum` o CGI RFC-3875) con visor 3D en HTML5 Canvas y clasificación multi-clúster.
- GUI de escritorio con cuatro pestañas, visor 3D y atajos globales.
- No dispone de tool calling, agentes ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Plegamiento distribuido en clúster doméstico: desplegar `fold-node` en equipos Windows y Linux heterogéneos para ejecutar réplicas MREMD y agregar resultados mediante el ledger ACID, aprovechando el descubrimiento mDNS para configuración sin intervención manual.
- Análisis cinético de trayectorias: usar `fold-msm` para construir MSMs reversibles a partir de trayectorias de C-alfa, obtener tiempos de plegamiento vía teoría de caminos de transición y exportar macroestados en `.pdb` para inspección estructural.
- Federación WAN entre laboratorios: sincronizar varios clústeres mediante `fold-sync` detrás de Apache con `mod_proxy_http` o `mod_cgid`, con consenso Raft y firmas ed25519 para garantizar integridad entre sitios.
- Docencia e investigación con presupuesto limitado: montar un Beowulf con hardware de consumo y la GUI de supervisión para visualizar conformaciones 3D y paisajes de energía libre en tiempo real.
- Reproducibilidad y auditoría: aprovechar el almacenamiento direccionado por contenido con blake3 y las comprobaciones canario deterministas para verificar resultados y detectar corrupción.
- Integración en pipelines científicos: consumir las salidas SVG, CSV y JSON de las superficies PMF en flujos de análisis posteriores o dashboards.
- Supervisión remota: usar el dashboard público de solo lectura en `/beofold/dashboard` para monitorizar el estado del clúster y la clasificación multi-clúster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo declara una paridad CPU/GPU inferior a 1e-4 en las interacciones no enlazadas y cuatro puertas de verificación biofísica, sin cifras comparativas de rendimiento, tiempos de plegamiento ni precisión frente a estructuras de referencia.

## Requisitos de hardware

- No aplica VRAM en el sentido de inferencia de modelos: el motor puede usar GPU vía `wgpu` (WGSL) para interacciones no enlazadas, con ejecución CPU pura como alternativa.
- GPU recomendadas: no disponibles; `wgpu` es multiplataforma y cross-vendor, por lo que en principio funciona en GPUs de AMD, Intel y NVIDIA compatibles con ese backend.
- Ejecución en CPU con `rayon` sobre rejillas de vecinos 3D; el tamaño de memoria depende del número de átomos y réplicas, no disponible.
- Despliegue: binarios `fold-node`, `fold-sync` y `fold-gui`; servidor web compatible con Apache `mod_proxy_http` y `mod_cgid`; no se mencionan vLLM, llama.cpp ni Ollama (no aplican).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Licencia | Distribución | Notas |
|---|---|---|---|---|
| BeoFold v1.4.0 | MD + MSM en Rust | GPL-3.0-or-later | Clúster Beowulf + federación WAN | Enfoque en despliegue doméstico y verificación criptográfica |
| GROMACS | MD | LGPL | HPC y clústeres | Madurez y ecosistema amplios; no disponible comparación de rendimiento |
| OpenMM | MD | MIT | GPU/CPU | API Python; no disponible comparación de rendimiento |
| Folding@home | Cómputo voluntario | no disponible | Cliente distribuido | BeoFold adopta coordenadas PRCG compatibles con su protocolo |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento; cualquier uso en ese sentido es inadecuado.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft para uso comercial y distribución de derivados; verificar compatibilidad antes de integrar en productos propietarios.
- Los metadatos de Hugging Face no declaran licencia, idiomas ni pipeline, lo que dificulta la verificación automática de términos de uso.
- El repositorio registra 0 descargas y 0 likes, sin evidencia pública de validación independiente.
- No se han publicado benchmarks de precisión frente a estructuras experimentales ni comparaciones con GROMACS u OpenMM.
- El campo de fuerzas es de disolvente implícito; no captura efectos explícitos del agua ni iones, lo que limita su aplicabilidad a ciertos sistemas.
- La federación WAN y el consenso Raft introducen complejidad operativa y posibles modos de fallo en redes heterogéneas.
- Riesgo de resultados no reproducibles si no se fijan semillas y parámetros de muestreo; la model card no detalla valores por defecto.
- No disponible información sobre sesgos, alucinaciones o limitaciones de contexto por no tratarse de un modelo generativo.

## Enlaces

- [Hugging Face: crvscience/crvscience-beofold](https://huggingface.co/crvscience/crvscience-beofold)
- [MREMD (referencia citada)](https://pmc.ncbi.nlm.nih.gov/articles/PMC1302658/)
- [Folding@home science](https://foldingathome.org/science/folding)
- [Prinz-Noé reversible detailed-balance MLE](https://pubs.aip.org/aip/jcp/article/134/17/174105/699460/Markov-models-of-molecular-kinetics-Generation-and)
- [PCCA+ metastable macrostate coarse-graining](https://www.mdpi.com/2079-3197/6/1/20)
- [Apache mod_proxy_http](https://httpd.apache.org/docs/current/mod/mod_proxy_http.html)
- [Apache mod_cgid](https://httpd.apache.org/docs/current/mod/mod_cgid.html)
- [crate rkyv](https://crates.io/crates/rkyv)
- [crate lz4_flex](https://crates.io/crates/lz4_flex)
- [crate blake3](https://crates.io/crates/blake3)
- [crate ed25519-dalek](https://crates.io/crates/ed25519-dalek)
- [crate rayon](https://crates.io/crates/rayon)
- [crate redb](https://crates.io/crates/redb)
- [crate mdns-sd](https://crates.io/crates/mdns-sd)
- [crate quinn](https://crates.io/crates/quinn)
- [crate rustls](https://crates.io/crates/rustls)
- [crate reqwest](https://crates.io/crates/reqwest)
- [crate axum](https://crates.io/crates/axum)
- [crate eframe](https://crates.io/crates/eframe)
- [crate egui](https://crates.io/crates/egui)
- [pdbtbx](https://docs.rs/pdbtbx)
- [wgpu](https://docs.rs/crate/wgpu/latest)

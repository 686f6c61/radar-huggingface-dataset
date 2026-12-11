# diaokx/TcrCraft

## Resumen

TcrCraft es un conjunto de recursos de inferencia para generación y predicción de unión de receptores de células T (TCR), publicado por el usuario diaokx en Hugging Face. El repositorio no contiene el código fuente ni la lógica de inferencia, sino únicamente los pesos empaquetados en dos archivos comprimidos que deben ejecutarse desde un directorio de código TcrCraft separado, no distribuido en este repositorio. Se compone de dos modelos complementarios: TcrCraft-G, un modelo de difusión condicional all-atom afinado a partir de BoltzGen que genera la geometría de las regiones determinantes de complementariedad (CDR) del TCR, y TcrCraft-B, un predictor de unión que combina un BERT congelado, una CNN, un Pairformer y una cabeza de lectura de predicción.

La relevancia del proyecto radica en su enfoque específico sobre el diseño computacional de TCR, un dominio con aplicaciones directas en inmunoterapia y desarrollo de fármacos. TcrCraft-G produce geometrías all-atom y secuencias mediante inverse folding, mientras que TcrCraft-B estima una puntuación de unión entre 0 y 1 a partir de secuencias CDR3α/β, péptido, nombre MHC estándar, especie y campos V/J, sin requerir una estructura como entrada durante la inferencia.

La información disponible es limitada: el repositorio tiene 0 descargas y 0 likes, no declara licencia, idiomas ni pipeline, y no se han publicado benchmarks, datos de entrenamiento detallados ni especificaciones de arquitectura más allá de la descripción funcional de la model card. El tamaño total del repositorio es de 2,1 GB, dominado por el archivo TcrCraft-G.zip (aproximadamente 1,99 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TcrCraft-G: difusión condicional all-atom (fine-tuned de BoltzGen). TcrCraft-B: BERT congelado + CNN + Pairformer + readout de predicción de unión |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio biológico, no lingüístico) |
| Licencia | no disponible para el repositorio; state_only.pt conserva licencia MIT upstream de BoltzGen |
| Formato de pesos | checkpoints PyTorch (.ckpt, .pt) empaquetados en ZIP; salidas en CIF, PDB y JSON |

## Arquitectura y entrenamiento

TcrCraft-G es un modelo de difusión condicional all-atom afinado a partir de BoltzGen. Toma como entrada el pMHC, el framework del TCR, información de residuos y una máscara de diseño de CDR, y genera geometría de CDR, estructuras all-atom en formato CIF y esqueletos en JSON/PDB. Las secuencias finales se obtienen mediante inverse folding, para lo cual se proporciona state_only.pt, un checkpoint compatible con BoltzIF derivado de BoltzGen.

TcrCraft-B combina un codificador BERT congelado, una CNN, un Pairformer y una cabeza de lectura de predicción de unión. Se entrena con supervisión estructural, pero en inferencia no requiere estructura: acepta CDR3α/β, péptido, nombre MHC estándar (por ejemplo HLA-A02:01), especie y campos V/J, y devuelve un binding_score entre 0 y 1. La codificación del MHC se realiza mediante una tabla de búsqueda interna, por lo que no es necesario aportar pseudo-secuencias. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de geometría de CDR de TCR mediante difusión condicional all-atom (TcrCraft-G).
- Generación de secuencias de CDR mediante inverse folding (ruta BoltzIF o ESM-IF1).
- Predicción de unión TCR-pMHC con puntuación entre 0 y 1 (TcrCraft-B).
- Entrada de MHC por nombre estándar con tabla de búsqueda interna, sin pseudo-secuencias.
- Manejo de campos de especie y V/J en la predicción de unión.
- Salidas estructuradas en CIF, PDB y JSON para integración en pipelines.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo general.

## Casos de uso

- Diseño de CDR de TCR para inmunoterapia: TcrCraft-G genera geometrías all-atom y secuencias candidatas de CDR a partir de un pMHC y un framework dados, lo que permite explorar variantes de TCR sin cristalografía previa.
- Filtrado previo de candidatos TCR: TcrCraft-B asigna un binding_score entre 0 y 1 a pares CDR3α/β-péptido-MHC, lo que permite priorizar experimentalmente solo las combinaciones con mayor probabilidad de unión.
- Análisis de especificidad frente a alelos MHC: al aceptar nombres MHC estándar como HLA-A02:01, el modelo permite evaluar de forma sistemática la unión frente a distintos alelos sin construir pseudo-secuencias manualmente.
- Integración en pipelines de descubrimiento: las salidas en CIF, PDB y JSON facilitan el encadenamiento con herramientas de docking, simulación molecular o scoring estructural posterior.
- Estudio de repertorios TCR: la predicción de unión sobre CDR3α/β y campos V/J permite anotar repertorios secuenciados y priorizar clones de interés.
- Generación de secuencias mediante inverse folding: la ruta BoltzIF (con state_only.pt) o ESM-IF1 permite convertir esqueletos generados en secuencias concretas para síntesis y validación experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el autor indica crear un entorno conda con GPU (`tcrcraft`), sin especificar modelos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución mediante el directorio de código TcrCraft con `run.py` y el entorno conda `tcrcraft`; soporte de BoltzIF y ESM-IF1 para inverse folding. No se documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TcrCraft | Difusión + predictor de unión TCR | pMHC, framework TCR, CDR3α/β, MHC, V/J | Geometría CDR, CIF/PDB/JSON, binding_score | no disponible (state_only.pt MIT) | Pesos en HF, código separado |
| BoltzGen | Difusión all-atom (modelo base) | Estructura molecular | Estructura all-atom | MIT (upstream) | Público |
| BoltzIF | Inverse folding | Esqueleto | Secuencia | MIT (upstream) | Público |
| ESM-IF1 | Inverse folding | Esqueleto | Secuencia | no disponible en esta ficha | Público |

No se dispone de datos de rendimiento comparativo entre TcrCraft y alternativas específicas de predicción de unión TCR-pMHC en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo pesos de inferencia; el código fuente TcrCraft debe obtenerse por separado y no está enlazado en la model card.
- No se declara licencia para el repositorio ni para TcrCraft-G y TcrCraft-B; solo state_only.pt conserva la licencia MIT de BoltzGen. El uso comercial queda sin definir.
- No hay información sobre sesgos, tasas de alucinación ni validación experimental publicada.
- El modelo opera en un dominio biológico especializado; no es un modelo de lenguaje general y no admite prompts arbitrarios.
- TcrCraft-B requiere nombres MHC estándar y campos V/J válidos; entradas fuera de la tabla de búsqueda interna pueden no codificarse correctamente.
- El binding_score es una predicción computacional y no sustituye la validación experimental de unión.
- Repositorio sin descargas ni likes, lo que impide evaluar su adopción o robustez en la comunidad.
- No se documentan límites de longitud de secuencia, tamaño de pMHC ni restricciones de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diaokx/TcrCraft
- README en chino simplificado: README.zh-CN.md (referenciado en la model card, dentro del repositorio)
- Licencia de state_only.pt (MIT, upstream BoltzGen): LICENSE (dentro del repositorio)

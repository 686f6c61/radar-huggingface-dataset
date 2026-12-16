# mobilint/CLIP_ReID_ViT_B_16_Market1501

## Resumen

CLIP_ReID_ViT_B_16_Market1501 es un modelo de extraccion de caracteristicas de imagen especializado en re-identificacion de personas (person ReID), desarrollado por Mobilint. Se basa en el trabajo CLIP-ReID de Syliz517 y utiliza una arquitectura ViT-B/16 (Vision Transformer con parches de 16x16) para generar embeddings de personas que permiten reconocer al mismo individuo en distintas camaras o vistas.

El modelo se distribuye principalmente en formato ONNX y en el formato propietario MXQv7 de Mobilint para su despliegue en la plataforma aries-rb, con modos de ejecucion single, multi, global4 y global8. Segun la model card, alcanza un mAP de 0,89559 sobre el conjunto de evaluacion Market1501 (19.281 muestras), con una retencion del 99,9 % respecto al modelo de referencia.

Su relevancia practica radica en que ofrece un pipeline de ReID ya compilado y verificado para inferencia en hardware de borde de Mobilint, con licencia MIT, aunque su ambito es muy especifico: no es un modelo generativo, sino un extractor de caracteristicas para tareas de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 (base de CLIP-ReID) |
| Parametros totales | no disponible (el repo ocupa 0,2 GB; el fichero MXQ pesa 93.647.389 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | no disponible; se distribuye un artefacto MXQv7 compilado |
| Idiomas soportados | no disponible (no aplica: tarea de vision) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (formato propietario de Mobilint) y ONNX |

## Arquitectura y entrenamiento

El modelo deriva de CLIP-ReID, un enfoque que reutiliza el codificador visual de CLIP (en esta variante, ViT-B/16) y lo adapta a la tarea de re-identificacion de personas mediante entrenamiento especifico sobre el dataset Market1501. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de refuerzo o ajuste fino con preferencias; unicamente indica la fuente (repositorio CLIP-ReID de Syliz517) y el protocolo de evaluacion.

La innovacion practica del artefacto publicado no esta en el entrenamiento, sino en la compilacion: el modelo se exporta a MXQv7 (sha256 `a9b30ab43c19ed2889f6d42ac657109cead57fbe046fc6c8233c26ea0d852d2f`) mediante el toolchain de Mobilint (hash `2ce0bc8a4676`) y admite cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) sobre la plataforma aries-rb, con un esquema de inferencia `all`.

## Capacidades

- Extraccion de embeddings de imagen orientados a re-identificacion de personas.
- Comparacion de identidades mediante similitud entre embeddings (protocolo query-gallery de Market1501).
- Inferencia en cuatro modos de ejecucion: `single`, `multi`, `global4` y `global8`.
- Despliegue en formato MXQv7 sobre hardware aries-rb de Mobilint, y exportacion ONNX.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Seguimiento de personas entre camaras en entornos de videovigilancia: el modelo genera embeddings por deteccion y permite asociar la misma identidad en distintas vistas comparando similitudes, adecuado por su mAP de 0,89559 en Market1501.
- Control de acceso y verificacion de identidad en espacios fisicos: se compara el embedding de la persona detectada con una galeria de referencia para autorizar o denegar el paso.
- Analitica de afluencia en retail: contar visitantes unicos y medir tiempos de permanencia agrupando detecciones por identidad, evitando dobles conteos entre camaras.
- Busqueda visual de personas en archivos de video: indexar embeddings de detecciones y recuperar por similitud las apariciones de un individuo concreto.
- Despliegue en borde con hardware aries-rb: los modos `global4` y `global8` permiten ajustar el reparto de computo en el acelerador de Mobilint para integrar ReID en camaras o gateways con recursos limitados.
- Integracion en pipelines ONNX existentes: al estar disponible en ONNX, puede insertarse en un sistema de vision ya montado con ONNX Runtime para tareas de asociacion de identidades.
- Validacion de sistemas de ReID en investigacion: sirve como referencia compilada y verificada (release check 1.5.1, run `20261205T091501Z-a0778b41`) para comparar implementaciones propias sobre Market1501.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| mAP | 0,89559 | Market1501 (query-gallery) | 19.281 |
| Retencion de mAP | 99,896 % | Market1501 | 19.281 |

No se han publicado otros resultados de benchmarks (por ejemplo, Rank-1, Rank-5 o Rank-10) en la informacion disponible. El protocolo de evaluacion indicado es `market1501/market1501-reid-map@1` sobre el conjunto `market1501/test/query-gallery-19281`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ pesa 93.647.389 bytes (unos 93,6 MB), lo que sugiere un requisito de memoria muy reducido.
- GPU recomendadas: no disponible; el artefacto esta destinado a la plataforma aries-rb de Mobilint, no a GPU genericas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; al existir exportacion ONNX, podria ejecutarse en GPU de consumo mediante ONNX Runtime, pero no hay datos de rendimiento que lo respalden.
- Opciones de despliegue: runtime de Mobilint (formato MXQv7, modos `single`, `multi`, `global4`, `global8`) y ONNX Runtime para el artefacto ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP_ReID_ViT_B_16_Market1501 (Mobilint) | no disponible (ViT-B/16) | no aplica | mAP 0,89559 en Market1501 | MIT | Hugging Face y GitHub de Mobilint |
| CLIP-ReID (Syliz517, referencia) | ViT-B/16 (no disponible el conteo exacto) | no aplica | no disponible en la informacion | no disponible | GitHub |
| Otros modelos ReID de ViT-B/16 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas como OSNet, TransReID o FastReID.

## Limitaciones y advertencias

- Ambito restringido: es un extractor de caracteristicas para ReID, no un modelo generativo ni multimodal de proposito general.
- Entrenado y evaluado sobre Market1501; el rendimiento puede degradarse en dominios distintos (iluminacion, resolucion, angulos de camara, datasets como MSMT17 o DukeMTMC).
- Riesgo de sesgo: los datasets de ReID de personas pueden heredar sesgos demograficos y de escenarios de captura; no se documenta ningun analisis de sesgo.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la asociacion de identidades, con implicaciones eticas y legales en vigilancia.
- No hay informacion sobre el numero de parametros totales ni sobre cuantizaciones disponibles.
- La distribucion principal es en formato propietario MXQv7 vinculado a hardware aries-rb; el uso fuera de esa plataforma depende del artefacto ONNX, cuyas condiciones de ejecucion no se detallan.
- Restricciones de licencia: MIT permite uso comercial, pero el uso de ReID de personas esta sujeto a normativa de proteccion de datos (RGPD) y a legislacion local sobre videovigilancia.
- Los datos de evaluacion corresponden a un release check concreto (1.5.1, run `20261205T091501Z-a0778b41`); no se garantiza equivalencia con otras versiones del toolchain.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/CLIP_ReID_ViT_B_16_Market1501
- Repositorio CLIP-ReID (fuente): https://github.com/Syliz517/CLIP-ReID
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/person_reid/CLIP_ReID_ViT_B_16_Market1501

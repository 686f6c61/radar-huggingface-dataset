# mcl0222/BrainDINO

## Resumen

BrainDINO es un codificador visual (encoder) de tipo ViT-B/16 entrenado mediante aprendizaje autosupervisado sobre resonancias magneticas cerebrales (MRI) en 2D axiales. Lo desarrolla el usuario mcl0222 y se distribuye como pesos en formato PyTorch (`.pth`) dentro del ecosistema de DINOv3, la familia de modelos autosupervisados de Meta. El modelo parte de los pesos oficiales de DINOv3 y aplica un preentrenamiento continuado sobre cortes axiales de cerebro, lo que lo especializa en la extraccion de caracteristicas de imagen medica neurologica.

Su proposito principal es servir como extractor de caracteristicas congelado para tareas de imagen medica: a partir de un volumen NIfTI 3D sin craneo (skull-stripped), produce un vector de 768 dimensiones por sujeto promediando los tokens CLS de 128 cortes axiales. Esto lo hace util para clasificacion, recuperacion o analisis downstream sin necesidad de reentrenar el encoder.

Es relevante ahora porque demuestra la transferencia de modelos autosupervisados de proposito general (DINOv3) al dominio medico con un coste de adaptacion reducido, y porque publica un pipeline de inferencia reproducible paso a paso (normalizacion, remuestreo, agregacion). El repositorio ocupa 0,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/16 en formato DINOv3 |
| Parametros totales | no disponible (ViT-B/16, del orden de 86 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 224 x 224 por corte) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | dinov3-license (license: other) |
| Formato de pesos | PyTorch `.pth` (`braindino_vitb16.pth`, MD5 `9bcc5332eb9357ec9ef5181f2f21f7a7`) |

## Arquitectura y entrenamiento

BrainDINO es un ViT-B/16 configurado con los parametros de DINOv3: `layerscale_init=1e-5`, `n_storage_tokens=4`, `qkv_bias=False` y `mask_k_bias=True`. Se inicializa desde los pesos de DINOv3 y se somete a un preentrenamiento continuado (continued pretraining) autosupervisado sobre cortes axiales 2D de MRI cerebral. El objetivo de entrenamiento es el propio de DINOv3 (autodestilacion con profesor y estudiante, sin etiquetas), y el crop global usado durante el preentrenamiento fue de 256 x 256, aunque la extraccion de caracteristicas se realiza a 224 x 224.

El pipeline de inferencia recomendado por el autor es: entrada NIfTI 3D skull-stripped, recorte de intensidades al percentil 1 y 99 de los voxeles no nulos, z-score sobre esos voxeles, remuestreo trilineal a 128 cortes axiales, redimensionado bilineal de cada corte a 224 x 224, repeticion a 3 canales y extraccion del token CLS (`x_norm_clstoken`) de 768 dimensiones por corte. La agregacion final promedia los 128 tokens CLS para obtener un unico vector de 768 dimensiones por sujeto. No se requiere registro ni correccion de campo de inhomogeneidad. El autor indica que ejecuto el pipeline con autocast en bfloat16 sobre GPU.

## Capacidades

- Extraccion de caracteristicas de imagen medica: genera embeddings de 768 dimensiones por corte y por sujeto a partir de volumenes MRI cerebrales.
- Aprendizaje autosupervisado: no requiere etiquetas para producir representaciones, lo que facilita su uso como encoder congelado en tareas downstream.
- Procesamiento de volumenes 3D: acepta NIfTI skull-stripped y aplica un pipeline reproducible de normalizacion y remuestreo.
- Compatibilidad con el ecosistema DINOv3: los pesos se cargan con el codigo oficial de DINOv3 (`dinov3.models.vision_transformer.vit_base`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para extraccion de caracteristicas.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificacion de patologias cerebrales: el vector de 768 dimensiones por sujeto puede alimentar un clasificador ligero (regresion logistica, SVM o MLP) para distinguir grupos de pacientes, aprovechando que el encoder ya esta especializado en MRI axial.
- Recuperacion de casos similares (image retrieval): indexar los embeddings de sujetos en una base vectorial permite buscar resonancias con patrones morfologicos parecidos para apoyo diagnostico o estudios de cohorte.
- Analisis de cohortes a gran escala: al ser un encoder congelado y rapido, permite extraer caracteristicas de miles de volumenes sin reentrenar, util para estudios epidemiologicos o de biomarcadores de imagen.
- Preentrenamiento para tareas downstream: los pesos sirven como inicializacion para fine-tuning en segmentacion, deteccion de lesiones o prediccion de edad cerebral, reduciendo la necesidad de datos etiquetados.
- Control de calidad y agrupamiento no supervisado: los embeddings permiten detectar outliers, agrupar estudios por similitud y validar la homogeneidad de un dataset antes de entrenar otros modelos.
- Investigacion en aprendizaje autosupervisado medico: el modelo y su pipeline reproducible sirven como linea base para comparar estrategias de adaptacion de DINOv3 al dominio de neuroimagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,5 GB y el encoder ViT-B/16 en bfloat16 requiere del orden de 1-2 GB de VRAM para lotes pequenos, dato no confirmado en la ficha.
- GPU recomendadas: no disponible; el autor menciona ejecucion con autocast en bfloat16 sobre GPU, sin especificar modelo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del encoder, aunque no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: carga directa con PyTorch y el codigo oficial de DINOv3 (`dinov3.models.vision_transformer.vit_base`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BrainDINO (ViT-B/16) | no disponible (ViT-B/16) | 224 x 224 por corte, 128 cortes por sujeto | no disponible | dinov3-license | Hugging Face (mcl0222/BrainDINO) |
| DINOv3 ViT-B/16 (base) | no disponible | 224 x 224 (crop global 256 x 256 en pretraining) | no disponible | dinov3-license | Repositorio oficial de Meta |
| Otros encoders de MRI autosupervisados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre MRI axiales de cerebro, su dominio queda restringido a ese tipo de imagen y no se garantiza generalizacion a otras modalidades.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden reflejar artefactos del dataset de preentrenamiento; no se documentan sesgos demograficos ni de adquisicion.
- Limitaciones de contexto o idioma: es un modelo de vision sin capacidades linguisticas; requiere volumenes NIfTI skull-stripped y sigue un pipeline de preprocesado concreto (percentiles 1-99, z-score, 128 cortes, 224 x 224).
- Restricciones de licencia: la licencia es `dinov3-license` (license: other), con enlace al archivo LICENSE.md del repositorio; deben revisarse las condiciones antes de uso comercial.
- Caveats para produccion: el modelo depende del codigo oficial de DINOv3 para cargarse; la carga usa `strict=False` y filtra claves de `dino_head`, `ibot` y `head.`; el autor advierte que el tamano 256 x 256 es el crop de preentrenamiento y no el tamano de entrada para extraccion. No se han publicado resultados de benchmarks ni detalles de la publicacion asociada ("details to follow on publication").

## Enlaces

- Hugging Face: https://huggingface.co/mcl0222/BrainDINO
- Licencia: https://huggingface.co/mcl0222/BrainDINO/blob/main/LICENSE.md
- Codigo oficial de DINOv3: https://github.com/facebookresearch/dinov3

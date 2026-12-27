# jiuhao/LumiOmini

## Resumen
LumiOmini es un sistema de edición interactiva de iluminación sobre imágenes de interiores desarrollado por Jiahao Niu y Xuankai Zhang (Sun Yat-sen University). Su propuesta central es el control espacial de la luz mediante campos de irradiancia en múltiples planos (MPLI, Multi-Plane Light Irradiance): el usuario edita la iluminación de una escena interior modificando campos de luz en distintos planos de profundidad, y un modelo de difusión los traduce en una imagen relitada coherente. Sobre esta representación se aplican seis controles versátiles (según la Figure 4 de la demo) y trayectorias de doble luz (teaser de la Figure 1).

Técnicamente, LumiOmini no es un modelo base, sino un adaptador LoRA de rango 64 entrenado sobre FLUX.2-klein-base-4B, acompañado de un codificador/condicionador MPLI de cuatro planos cuyas estadísticas de normalización se guardan aparte en stats.json. El repositorio distribuye únicamente el checkpoint del adaptador y el codificador compartido (~499 MB en safetensors), además de embeddings de prompts cacheados (prompts.pth y negative_prompt.pth), por lo que requiere descargar FLUX.2-klein-base-4B por separado.

Aunque el README indica que fue entrenado sobre FLUX.2-klein-base-4B y publica sobre Hugging Face bajo Apache-2.0, la información disponible no documenta el proceso de entrenamiento ni métricas de evaluación. Los datos asociados al ID jiuhao/LumiOmini son escasos: 0 descargas, 0 likes y sin idiomas declarados; la información de procedencia y protocolo de benchmark no figura en los materiales proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA rank-64 adaptada a FLUX.2-klein-base-4B + codificador/condicionador compartido MPLI de 4 planos |
| Parametros totales | No disponible (checkpoint LoRA + condición ~499 MB; modelo base FLUX.2-klein-base-4B de 4B aparte) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; FLUX.2-klein-base-4B determina la ventana de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (lumiomini_g2_ft.safetensors ~499 MB); estadísticas en stats.json; embeddings en prompts.pth y negative_prompt.pth |

## Arquitectura y entrenamiento
LumiOmini combina dos piezas: un adaptador LoRA de rango 64 entrenado sobre FLUX.2-klein-base-4B (modelo de difusión de 4B parámetros) y un codificador/condicionador MPLI compartido que representa la iluminación como cuatro mapas de irradiancia en planos separados. Los campos MPLI se normalizan con estadísticas log-normalizadas precalculadas en stats.json, y la edición se aplica a partir de embeddings de prompt positivo y negativo cacheados (prompts.pth y negative_prompt.pth), lo que evita recalcular codificaciones de texto durante la inferencia.

No se han publicado en la información proporcionada ni el número de tokens/imágenes de entrenamiento, ni la composición del dataset, ni si hubo pasos de RLHF/DPO. La innovación declarada es la condición espacial MPLI de cuatro planos, que permite controles interactivos sobre la iluminación sin reentrenar el modelo base (adaptación vía LoRA). El checkpoint se guarda en un único fichero safetensors de ~499 MB que contiene el LoRA del modelo de difusión junto con el codificador/condicionador MPLI compartido.

## Capacidades
- Edición de iluminación en imágenes de interior (indoor relighting) con control espacial por planos de profundidad.
- Representación de iluminación mediante campos de irradiancia de cuatro planos (MPLI) con condicionado log-normalizado.
- Edición interactiva mediante seis controles versátiles (demostrados en la Figure 4 del proyecto).
- Soporte de trayectorias de doble luz para ediciones secuenciales (demostrado en la Figure 1 / teaser).
- Reutilización de embeddings de prompt positivos y negativos cacheados para acelerar la inferencia.
- Adaptación ligera sobre FLUX.2-klein-base-4B mediante LoRA (no requiere reentrenamiento del modelo base).
- No disponible: tool calling, capacidades de agente, multilingüismo, visión/audio o modo de razonamiento; no es un modelo de lenguaje general.

## Casos de uso
- Reiluminación de inmuebles para catalogados y fotografía publicitaria: una foto de interior puede recolorearse o reforzarse con luz direccional y calibraje de color sin volver a fotografiar la escena, ajustando los mapas MPLI de los cuatro planos.
- Edición interactiva de escenas para visualización arquitectónica: los seis controles versátiles permiten añadir o mover fuentes de luz y cambiar dirección/color de las existentes, manteniendo la geometría y los objetos originales.
- Procesos iterativos de dirección de arte: la trayectoria de doble luz permite encadenar ediciones sobre la misma escena, útil para comparar propuestas de iluminación día/noche o cálida/fría en una sola sesión.
- Postproducción de interiores en fotografía de inmobiliaria: corregir sombras duras o fundidos de ventana de origen y equilibrar la exposición entre planos sin cambiar el mobiliario.
- Data augmentation para entrenamiento de detectores y segmentadores: generar múltiples variantes de iluminación de una misma escena de interior para hacer más robustos los modelos de visión que operen en condiciones cambiantes.
- Previsualización en herramientas de diseño de interiores: integrar el inferidor (Python) en un editor que pase coordenadas de luz y parámetros de MPLI al modelo para obtener previsualizaciones casi instantáneas antes de renderizar con motor offline.
- Reiluminación para efectos visuales y videojuegos: ajustar la coherencia lumínica de fotografías de set con la iluminación de una escena 3D pasando el mapa de luz MPLI como condición.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; depende del modelo base FLUX.2-klein-base-4B (4B parámetros) más el adaptador LoRA (~499 MB) y el condicionador MPLI. Como referencia, un modelo de difusión de 4B suele requerir aproximadamente 10-12 GB en fp16 y 8 GB en cuantizaciones de 8 bits, valores no verificados en la información del proyecto.
- GPU recomendadas: no disponibles; el proyecto no publica requisitos. Por tamaño de base 4B, cabría en GPUs de consumo tipo RTX 4090 (24 GB) y, con cuantización, en GPUs de 12-16 GB; no confirmado.
- Cabe en consumer GPU: probable con el modelo base de 4B, pero no verificado en la documentación.
- Opciones de despliegue: el proyecto oficial ofrece inferencia en Python (infer_teaser.py, infer_figure4.py) con dependencias instalables vía requirements.txt; no hay scripts de vLLM, llama.cpp ni Ollama en la información disponible. No es un formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se ha encontrado en la información proporcionada el listado de alternativas exactas con las que comparar; se indican a continuación candidatos de la categoría "relighting de interiores" solo como referencia cualitativa y sin datos de los mismos en esta ficha.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LumiOmini (jiuhao) | LoRA rank-64 sobre FLUX.2-klein-base-4B + MPLI 4 planos | ~499 MB adaptador; base 4B | No disponible | Apache-2.0 | Hugging Face (repo 0.5 GB) |
| IC-Light | Modelo de relighting | No disponible | No disponible | No disponible | No disponible |
| Relightful Harmonization | Modelo de relighting | No disponible | No disponible | No disponible | No disponible |

Nota: los valores de las filas de IC-Light y Relightful Harmonization no están en la información suministrada; se marcan como "no disponible" para cumplir sin inventar datos.

## Limitaciones y advertencias
- Modelo especializado únicamente en iluminación de imágenes de interiores: no es un LLM ni un modelo multimodal general; no ofrece asistente conversacional ni generación de texto.
- Requiere FLUX.2-klein-base-4B como base, no incluido en el repositorio de LumiOmini: el despliegue real ocupa mucho más de los ~0,5 GB del repo.
- Sin benchmarks publicados en la información disponible; no hay evidencia cuantitativa de coherencia geométrica, fidelidad de color o artefactos.
- Repositorio con 0 descargas y 0 likes y creado el 2026-12-27: proyecto reciente y de baja exposición; no se ha validado en producción.
- Sesgos y alucinaciones: no documentados, pero como modelo generativo de imagen de difusión se presume riesgo de deformación de objetos finos, cambios no deseados en la geometría de la escena y artefactos de color; advertencia no verificada con pruebas.
- Idiomas soportados: no declarados; los prompts de edición están cacheados (prompts.pth), por lo que cambiar de idioma o de texto de edición puede requerir recodificar con el codificador de texto de FLUX.2-klein-base-4B.
- Licencia Apache-2.0 del adaptador: la licencia del modelo base FLUX.2-klein-base-4B debe verificarse por separado antes de uso comercial; la información disponible no la incluye.
- Dependencias de librería: la inferencia se realiza con scripts del repositorio (requirements.txt, infer_teaser.py, infer_figure4.py); no hay integración verificada con servidores estándar (vLLM/TGI), y no se reporta compatibilidad con GGUF.

## Enlaces
- Hugging Face: https://huggingface.co/jiuhao/LumiOmini
- Página del proyecto: https://grumpysloths.github.io/LumiOmini/
- Código en GitHub: https://github.com/GrumpySloths/LumiOmini
- Paper (citation BibTeX): artículo preprint de arXiv, año 2026, título "LumiOmini: Spatially-Grounded Interactive Lighting Editing for Indoor Images"; enlace directo no disponible.

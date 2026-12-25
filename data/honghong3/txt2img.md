# honghong3/TXT2IMG

## Resumen

TXT2IMG es un modelo experimental de generación de imágenes a partir de texto desarrollado por honghong3 (SAVANA AI), publicado en Hugging Face bajo licencia MIT. Se trata de un modelo de difusión con arquitectura MMDiT (Multimodal Diffusion Transformer) de 4.000 millones de parámetros, entrenado en tres etapas que alcanzan resoluciones de hasta 2048 x 2048. Su propósito declarado es servir como validación temprana de la infraestructura de entrenamiento antes de abordar modelos multimodales más ambiciosos (imagen y texto a audio y vídeo, y posteriormente vídeo y audio a acción).

Es relevante por su carácter abierto (pesos en safetensors, licencia MIT) y por documentar de forma transparente su proceso de entrenamiento en tres fases, con tamaños de parche de 2 y 1 píxel. Sin embargo, el propio autor advierte de que es un modelo experimental que no recibirá más actualizaciones, y que el checkpoint en este repositorio está siendo migrado (de VER9 a VER10), lo que limita su fiabilidad para uso en producción.

No se dispone de información sobre el dataset de entrenamiento (número de tokens, composición), procesos de ajuste por preferencias ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MMDiT (Multimodal Diffusion Transformer) |
| Parámetros totales | 4B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (anteriormente .pt) |
| Tarea (pipeline) | text-to-image |
| Resolución máxima de entrenamiento | 2048 x 2048 (etapa 3) |
| Autoencoder externo | DC-AE f32c32 (compresión 32x, 32 canales latentes) |
| Codificador de texto externo | T5-Large |
| Tamaño del repositorio | 79,2 GB |
| Fecha de creación | 2026-11-20 |
| Última actualización | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MMDiT (Multimodal Diffusion Transformer) de 4.000 millones de parámetros, combinada con dos componentes externos: un autoencoder DC-AE f32c32 que comprime las imágenes 32 veces con 32 canales latentes, y un codificador de texto T5-Large para procesar las indicaciones textuales. Este esquema es habitual en modelos de difusión de última generación, donde el codificador de texto condiciona la generación latente y el autoencoder gestiona la conversión entre espacio de píxeles y espacio latente.

El entrenamiento se estructuró en tres etapas documentadas en la model card: una pre-entrenamiento (etapa 1) de 600.000 pasos con tamaño de parche 2 y resolución máxima de 1024 x 1024; una primera fase de ajuste fino (etapa 2) de 100.000 pasos con tamaño de parche 1 y resolución máxima de 1024 x 1024; y una segunda fase de ajuste fino (etapa 3) de 300.000 pasos con tamaño de parche 1 y resolución máxima de 2048 x 2048. No se proporcionan datos sobre el número total de tokens de entrenamiento, la composición del dataset, ni la existencia de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Generación de imágenes a partir de descripciones textuales en inglés (text-to-image).
- Generación a resoluciones de hasta 2048 x 2048, gracias a las etapas de ajuste fino con tamaño de parche 1.
- Inpainting (la model card menciona que las tareas de muestreo e inpainting se ejecutan como trabajos en segundo plano en el backend FastAPI).
- Procesamiento de indicaciones con codificador de texto T5-Large.
- Backend propio en FastAPI con encolado de trabajos, sondeo de progreso, vista previa en vivo y cancelación.
- Interfaz de usuario propia (UI) documentada en el repositorio del proyecto.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- **Prototipado de ilustraciones para desarrollo de producto**: generar conceptos visuales rápidos a partir de descripciones textuales en inglés, aprovechando la resolución de hasta 2048 x 2048 para evaluar composiciones antes de recurrir a diseño manual.
- **Investigación sobre arquitecturas MMDiT**: el modelo sirve como referencia reproducible para estudiar cómo afectan el tamaño de parche (2 frente a 1) y las fases de ajuste fino en la calidad de la generación, dado que la model card documenta las tres etapas con sus pasos y resoluciones.
- **Validación de pipelines de entrenamiento de difusión**: al ser un modelo declarado como "early validation", puede emplearse en laboratorios para comprobar la integración de autoencoders DC-AE y codificadores T5-Large en un pipeline completo antes de escalar a modelos multimodales.
- **Integración en aplicaciones web con backend FastAPI**: el proyecto proporciona una API con trabajos en segundo plano, sondeo de progreso y vista previa en vivo, lo que permite incorporar generación de imágenes e inpainting en aplicaciones internas sin construir la infraestructura desde cero.
- **Generación de material visual para entornos controlados**: con licencia MIT, puede usarse para crear ilustraciones de dominio público en proyectos open source, siempre que el equipo de desarrollo asuma la supervisión manual dado el carácter experimental del modelo.
- **Educación y divulgación técnica**: como ejemplo abierto de flujo de trabajo text-to-image (clonar, crear entorno virtual, instalar requisitos y ejecutar `main.py`), resulta útil para enseñar despliegue local de modelos de difusión.
- **Inpainting asistido en edición de imágenes**: el soporte de inpainting vía backend permite eliminar o reconstruir regiones de una imagen existente a partir de una indicación textual, un caso práctico para retoque en proyectos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 79,2 GB, lo que da una referencia del espacio en disco necesario para descargar los pesos en safetensors.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4B parámetros y un autoencoder DC-AE y un T5-Large adicionales, se espera un requisito elevado (los 79,2 GB del repo apuntan a que el checkpoint completo no cabe en GPUs de consumo sin cuantización ni descarga parcial), pero no se confirma la cifra.
- GPUs recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la documentación no lo indica.
- Opciones de despliegue: el proyecto proporciona un backend propio en FastAPI (ejecutable con `uvicorn main:app --reload`) y un script `main.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de métricas que permitan una comparativa fiable con otros modelos de text-to-image de 4B parámetros. Se indica "no disponible" para el resto de la comparativa.

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TXT2IMG (honghong3) | 4B | 2048 x 2048 | no disponible | MIT | Hugging Face (experimental, sin actualizaciones) |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Carácter experimental**: el autor advierte explícitamente de que el modelo no recibirá actualizaciones y sirve solo como validación temprana del pipeline de entrenamiento.
- **Checkpoint en migración**: los pesos en Hugging Face se están actualizando de VER9 a VER10; la versión activa debe consultarse en `version.py`, por lo que la reproducibilidad puede verse afectada.
- **Solo inglés**: el campo `language` declara únicamente "en"; no hay soporte multilingüe documentado.
- **Riesgo de alucinación visual**: no se documentan evaluaciones de fidelidad de la generación respecto a la indicación; dado que no hay benchmarks ni métricas publicadas, no puede garantizarse la calidad en producción.
- **Sesgos no caracterizados**: no se proporciona información sobre sesgos de género, etnia u otras dimensiones en el dataset de entrenamiento.
- **Sin datos de dataset**: se desconoce la composición del corpus de entrenamiento, lo que impide evaluar riesgos de memorización o reproducción de contenido protegido.
- **Licencia MIT aplicada a los pesos**: aunque el autor declara MIT, se recomienda revisar también las licencias de los componentes externos (DC-AE y T5-Large) antes de uso comercial.
- **Requisitos de cómputo elevados**: el tamaño del repositorio (79,2 GB) sugiere que el despliegue en entornos de consumo no es trivial.
- **Sin integración con ecosistemas estándar**: no se mencionan formatos GGUF, integraciones con vLLM u Ollama, ni cuantizaciones oficiales.
- **Documentación dispersa**: la información técnica relevante (arquitectura, UI, estado de entrenamiento) está repartida entre el repo de GitHub y el README, sin ficha técnica consolidada.

## Enlaces

- Hugging Face: https://huggingface.co/honghong3/TXT2IMG
- Pesos del modelo (versión anterior, en actualización a VER10): https://huggingface.co/honghong3/VER9
- Repositorio GitHub del proyecto: https://github.com/FREEANIMA/diffusion-inference.git
- Apoyo al proyecto (Ko-fi): https://ko-fi.com/savana_ai
- Documentación interna referenciada en la model card (rutas del repositorio): `CHANGELOG.md`, `docs/training.md`, `docs/architecture.md`, `docs/ui.md`, `docs/tree.md`, `version.py`

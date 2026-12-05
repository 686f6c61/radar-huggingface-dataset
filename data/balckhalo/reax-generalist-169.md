# balckhalo/reax-generalist-169

## Resumen

Reax-generalist-169 es un modelo de clasificación de texto derivado por fine-tuning del modelo base MachinePulseAI/karpo-decision-31B, publicado por el usuario balckhalo en Hugging Face. El repositorio tiene un tamaño de 52,8 GB, lo que es coherente con un modelo de aproximadamente 31 000 millones de parámetros en precisión de 16 bits, y se distribuye en formato safetensors bajo licencia Apache 2.0. El acceso está restringido: es necesario aceptar las condiciones en la plataforma antes de poder descargar los pesos.

La información pública disponible es muy limitada. No se han publicado datos sobre el proceso de entrenamiento, la composición del dataset, los idiomas soportados ni resultados de benchmarks. El modelo no registra descargas ni interacciones en el momento de redactar esta ficha, y la model card no aporta detalles técnicos más allá de las etiquetas del repositorio.

Por su categorización (pipeline de text-classification, etiquetas decision-model y reax) y su base, cabe interpretarlo como un modelo orientado a tareas de decisión o clasificación sobre texto, probablemente construido sobre una arquitectura tipo Gemma 4 según la etiqueta gemma4. Cualquier uso en producción debería ir precedido de una evaluación propia, dado que no existe documentación verificable sobre su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta gemma4 sugiere familia Gemma 4; sin confirmar) |
| Parametros totales | No disponible (el nombre y el tamaño del repo, 52,8 GB, sugieren ~31B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. La etiqueta gemma4 del repositorio apunta a que el modelo base MachinePulseAI/karpo-decision-31B podría estar construido sobre la familia Gemma 4 de Google, pero no hay confirmación en la información disponible. Tampoco se detalla si se trata de un transformer denso o de una variante con mezcla de expertos.

Respecto al entrenamiento, se desconoce el número de tokens utilizados, la composición del dataset de fine-tuning, si hubo etapas de ajuste por preferencias (RLHF o DPO) o qué técnica de alineación se aplicó. La única información disponible es que se trata de un fine-tuning del modelo base karpo-decision-31B, orientado presumiblemente a clasificación de texto y toma de decisiones, sin más detalles técnicos publicados.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, por lo que su función principal esperada es asignar etiquetas o categorías a entradas de texto.
- Toma de decisiones: las etiquetas decision-model y reax sugieren un uso orientado a sistemas de decisión automatizada, aunque no se especifica el formato de salida.
- Generación de texto: no confirmada; al derivar de un modelo de lenguaje de gran tamaño podría conservar capacidades generativas, pero no está documentado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de tickets de soporte: el modelo podría asignar categorías y prioridades a incidencias entrantes en un helpdesk, aprovechando su pipeline de text-classification para enrutar automáticamente cada caso al equipo adecuado.
- Moderación de contenido en plataformas: uso como clasificador de textos potencialmente problemáticos, con etiquetas binarias o multiclase definidas por el integrador.
- Enrutamiento de consultas en asistentes conversacionales: clasificar la intención del usuario para derivar la petición a un flujo, herramienta o agente especializado.
- Análisis de sentimiento y clasificación de opiniones: procesamiento de reseñas o feedback de clientes para extraer categorías de satisfacción o queja.
- Filtrado y triaje documental: clasificación de documentos entrantes (contratos, facturas, correos) por tipo antes de pasarlos a un pipeline de extracción.
- Sistemas de decisión internos: integración como componente de scoring o clasificación en flujos de negocio (por ejemplo, evaluación de riesgo o elegibilidad), siempre con validación previa del comportamiento del modelo.

En todos los casos, la ausencia de documentación y benchmarks obliga a realizar una evaluación propia con datos representativos antes de cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con un tamaño de repo de 52,8 GB, la inferencia en FP16 requiere del orden de 60-70 GB de VRAM, incluyendo overhead de activaciones y caché KV.
- GPU recomendadas: para FP16, GPU de 80 GB como A100 o H100 (una sola unidad podría ser justa; dos en tensor parallel es la opción segura). Para BF16 con mayor margen, H100 80 GB o A100 80 GB.
- Cuantización: en 8 bits (int8) el modelo podría caber en una GPU de 40-48 GB (A6000, L40S); en 4 bits (NF4/GPTQ) podría aproximarse a 20-25 GB, lo que permitiría ejecución en RTX 4090 (24 GB) con margen ajustado. Estas estimaciones son teóricas: no se han publicado cuantizaciones oficiales.
- Cabe en GPU de consumo: probablemente en RTX 4090 o RTX 3090 solo con cuantización de 4 bits, sin confirmación oficial.
- Opciones de despliegue: vLLM o TGI para serving de alto rendimiento; llama.cpp u Ollama solo si se generan cuantizaciones GGUF (no publicadas). Para clasificación, un pipeline de transformers con PyTorch es la vía más directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables documentados en la información proporcionada, y el modelo base (MachinePulseAI/karpo-decision-31B) tampoco cuenta con datos públicos de rendimiento en esta ficha.

## Limitaciones y advertencias

- Ausencia total de documentación: no hay model card técnica, datos de entrenamiento ni evaluación publicada; el comportamiento real del modelo es desconocido.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la auditoría por terceros.
- Riesgo de alucinación y clasificaciones erróneas: sin benchmarks, no hay garantía de precisión en ninguna tarea concreta.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de género, raza, idioma o dominio.
- Idiomas no confirmados: no se especifica qué lenguas soporta; el uso en castellano requeriría validación específica.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base (karpo-decision-31B) por si imponen restricciones adicionales.
- Sin comunidad ni soporte: cero descargas y cero likes en el momento de la ficha; no hay issues, discusiones ni mantenimiento conocido.
- Fecha de creación futura en los metadatos (2026-12-04): conviene tratar los metadatos con cautela y verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balckhalo/reax-generalist-169
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B

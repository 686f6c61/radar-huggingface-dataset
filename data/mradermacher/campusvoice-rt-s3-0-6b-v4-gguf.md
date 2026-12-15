# mradermacher/campusvoice-rt-s3-0.6b-v4-GGUF

## Resumen

`campusvoice-rt-s3-0.6b-v4-GGUF` es la version cuantizada en formato GGUF del modelo `ekgP115/campusvoice-rt-s3-0.6b-v4`, un modelo conversacional de aproximadamente 596 millones de parametros orientado al idioma coreano. La cuantizacion la firma mradermacher, un conocido distribuidor de pesos GGUF para llama.cpp/Ollama, y se publica bajo licencia Apache 2.0.

El modelo base pertenece a la serie "campusvoice" y, por su nomenclatura y tamano (0,6B), apunta a un uso ligero de conversacion en tiempo real, probablemente en entornos educativos o de asistencia por voz en campus. La relevancia de esta ficha radica en que ofrece una via sencilla de desplegar el modelo en hardware modesto (incluso CPU) mediante los cuantizados Q4_K_M, Q5_K_M o Q8_0, ademas de incluir ficheros `mmproj` que sugieren soporte multimodal en el modelo base.

No obstante, la informacion publica disponible es muy escasa: no hay model card descriptiva del modelo original, no se detallan datos de entrenamiento, arquitectura interna ni benchmarks, y el unico idioma declarado es el coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 596.049.920 (aprox. 0,6B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base `ekgP115/campusvoice-rt-s3-0.6b-v4`. Los metadatos indican que es compatible con la libreria `transformers` y que tiene 596 millones de parametros, lo que encaja con un transformer decoder-only de tamano pequeno. La presencia de ficheros `mmproj` (multi-modal projector) en el repositorio GGUF sugiere que el modelo base podria tener capacidad multimodal (vision), aunque no se confirma en la documentacion disponible.

Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada. El tag `conversational` sugiere que el modelo esta ajustado para dialogos, pero se desconoce el metodo. No se han documentado innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en coreano (unico idioma declarado).
- Dialogo multi-turno (tag `conversational`).
- Posible capacidad multimodal (los ficheros `mmproj` indican soporte de proyeccion multimodal en el formato GGUF, aunque no se detalla que modalidad).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Capacidades multilingues: limitadas al coreano segun los metadatos.

## Casos de uso

- Asistente conversacional coreano en entornos educativos: el modelo, con 0,6B de parametros, puede ejecutarse en CPU o GPU de gama baja para ofrecer respuestas en coreano en un chatbot de campus o atencion al estudiante, con latencia baja gracias al tamano reducido.
- Despliegue en dispositivos de borde (edge): al caber en cuantizaciones Q4_K_M de ~0,5 GB, es viable en Raspberry Pi, moviles o portatiles sin GPU dedicada para asistentes locales en coreano.
- Prototipado rapido de pipelines conversacionales: util como modelo de pruebas en desarrollo antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 y a la disponibilidad de cuantizados listos para llama.cpp/Ollama.
- Integracion en aplicaciones de voz en tiempo real: el sufijo "rt" del nombre y el tamano sugieren uso en reconocimiento/respuesta conversacional de baja latencia, aunque la parte de voz no esta documentada en esta ficha.
- Filtrado o preprocesado de texto coreano: por su tamano, puede usarse como modelo auxiliar para tareas de clasificacion o generacion breve en coreano dentro de un pipeline mayor.
- Experimentacion academica con modelos pequenos: adecuado para investigacion sobre cuantizacion, eficiencia y despliegue de LLM en coreano, dado que se ofrecen 12 variantes de cuantizacion para comparar calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K/Q3_K_S) y 1,3 GB (f16), segun la cuantizacion elegida. Con Q4_K_M (~0,5 GB) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); tambien funciona en CPU.
- Cabe en consumer GPU: si, en practicamente todas las GPU modernas, incluidas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. Para el modelo base en transformers: vLLM o TGI (no confirmado).
- Latencia y throughput estimados: no disponibles; por el tamano (0,6B) se espera alta velocidad en CPU moderna y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| campusvoice-rt-s3-0.6b-v4-GGUF | 0,6B | no disponible | coreano | Apache 2.0 | GGUF |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K | multilingue (incl. coreano) | Apache 2.0 | GGUF/safetensors |
| Llama-3.2-1B-Instruct | 1,2B | 128K | multilingue (coreano limitado) | Llama 3.2 Community | GGUF/safetensors |
| Gemma-2-2B-it | 2,6B | 8K | multilingue | Gemma Terms | GGUF/safetensors |

Nota: los datos de los modelos comparativos son orientativos y no provienen de la informacion proporcionada en esta busqueda; se incluyen como referencia de categoria. No hay benchmarks del modelo campusvoice para comparar rendimiento.

## Limitaciones y advertencias

- Documentacion muy escasa: no hay model card descriptiva del modelo base, ni datos de entrenamiento, contexto o benchmarks, lo que dificulta evaluar su calidad real.
- Idioma limitado: solo se declara coreano; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea pobre.
- Riesgo de alucinacion: al ser un modelo de 0,6B sin datos de evaluacion, el riesgo de respuestas incorrectas o inventadas es alto, especialmente en tareas de conocimiento.
- Sesgos conocidos: no disponibles; al no haber informacion sobre el dataset, no se pueden evaluar sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original (`ekgP115/campusvoice-rt-s3-0.6b-v4`) por si difiere.
- Cuantizaciones de baja calidad: las variantes Q2_K y Q3_K_S/M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- No se han publicado cuantizados ponderados/imatrix por parte de mradermacher en el momento de la ficha.
- La capacidad multimodal sugerida por los ficheros `mmproj` no esta documentada ni confirmada en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/campusvoice-rt-s3-0.6b-v4-GGUF
- Modelo base: https://huggingface.co/ekgP115/campusvoice-rt-s3-0.6b-v4
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#campusvoice-rt-s3-0.6b-v4-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

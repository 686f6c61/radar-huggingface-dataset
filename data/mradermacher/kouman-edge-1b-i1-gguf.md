# mradermacher/kouman-edge-1b-i1-GGUF

## Resumen

Kouman Edge 1B es un modelo de lenguaje conversacional de 1.235.814.432 parámetros (aproximadamente 1,24 mil millones) desarrollado por Tree AI Lab, un laboratorio vinculado a Costa de Marfil. El modelo está diseñado específicamente para despliegue en el borde (edge AI) y dispositivos móviles, con soporte para lenguas minoritarias de África Occidental como el baoulé (bci) y el dioula (dyu), además de francés e inglés. La versión aquí descrita es una cuantización GGUF con imatrix producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp.

El modelo resuelve el problema de la falta de cobertura de lenguas africanas de bajos recursos en los LLM convencionales, ofreciendo un modelo compacto que cabe en dispositivos con recursos limitados. Su relevancia radica en combinar un tamaño reducido (apto para móviles) con capacidades multilingües que incluyen idiomas habitualmente ausentes en los modelos principales.

La ficha se centra en la versión cuantizada i1-GGUF, que ofrece un espectro amplio de cuantizaciones desde IQ1_S (0,5 GB) hasta Q6_K (1,1 GB), lo que la hace desplegable en una amplia gama de dispositivos, desde teléfonos de gama media hasta estaciones de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; basado en el modelo Tree-AI-lab/kouman-1.0-edge-1B) |
| Parametros totales | 1.235.814.432 (1,24 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de fichero imatrix) |
| Idiomas soportados | bci (baoulé), dyu (dioula), fr (francés), en (inglés) |
| Licencia | kouman-license-1.0 (uso no comercial; uso comercial y hosting requieren licencia de Tree AI Lab) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer conversacional. El modelo base (Tree-AI-lab/kouman-1.0-edge-1B) tiene 1.235.814.432 parámetros según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños optimizados para eficiencia. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste instructivo. La model card del autor original menciona un enfoque en edge AI y mobile, lo que sugiere optimización para inferencia en dispositivos con recursos limitados.

La versión aquí descrita es una cuantización GGUF con imatrix (importance matrix) generada por mradermacher, que produce cuantizaciones de 1 a 6 bits. El uso de imatrix permite preservar mejor la calidad en cuantizaciones agresivas (IQ1, IQ2) en comparación con cuantizaciones estáticas. El repositorio incluye también la versión estática en https://huggingface.co/mradermacher/kouman-edge-1b-GGUF.

## Capacidades

- Generación de texto conversacional en baoulé, dioula, francés e inglés.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Capacidades multilingües centradas en lenguas de África Occidental (bci, dyu) junto con francés e inglés.
- Optimizado para despliegue en el borde (edge AI) y dispositivos móviles.
- Compatible con llama.cpp y endpoints compatibles (según tags).
- No se especifica soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistentes conversacionales en lenguas minoritarias de Costa de Marfil: el modelo puede mantener diálogos en baoulé y dioula, cubriendo una necesidad desatendida por los LLM principales, en aplicaciones móviles sin conexión.
- Traducción asistida francés–baoulé/dioula: útil para servicios públicos, ONG y educación en regiones donde estas lenguas son predominantes pero carecen de herramientas digitales.
- Despliegue en dispositivos móviles de gama media: con cuantizaciones de 0,5–1,0 GB, el modelo cabe en la memoria RAM de teléfonos convencionales y puede ejecutarse con llama.cpp sin conexión a internet.
- Educación y alfabetización digital: un chatbot local que responda en la lengua materna del usuario, desplegable en escuelas rurales con hardware limitado.
- Atención al ciudadano en zonas con conectividad limitada: integración en quioscos o aplicaciones offline que respondan en francés y lenguas locales.
- Investigación lingüística: herramienta para generar y evaluar texto en bci y dyu, contribuyendo a la preservación y estudio de estas lenguas.
- Prototipado de aplicaciones edge AI: gracias a su tamaño reducido y a la disponibilidad de cuantizaciones IQ1–Q6, sirve como banco de pruebas para pipelines de inferencia en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: desde ~0,5 GB (i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS) hasta ~1,1 GB (i1-Q6_K). La cuantización recomendada i1-Q4_K_M ocupa ~0,9 GB.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con ≥2 GB de VRAM puede alojar las cuantizaciones mayores. Funciona en CPU sin GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050 en adelante, RTX 3060, RTX 4090) e incluso en iGPU y dispositivos móviles.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), endpoints compatibles con llama.cpp. No se menciona soporte de vLLM ni TGI para GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, se trata de un modelo de ~1,24 B parámetros, tamaño similar a otros modelos pequeños para edge (por ejemplo, la familia Qwen2.5-1.5B o Llama-3.2-1B), pero con la particularidad de cubrir lenguas africanas de bajos recursos. No se dispone de datos para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kouman Edge 1B (i1-GGUF) | 1,24 B | No disponible | bci, dyu, fr, en | kouman-license-1.0 (no comercial) | GGUF |
| Alternativas de ~1–1,5 B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la Kouman License 1.0 permite únicamente uso local, personal, de investigación o enseñanza. Cualquier uso comercial y cualquier hosting para terceros (API, SaaS, chatbot), incluso gratuito, requiere licencia de Tree AI Lab (contacto: ngangoulajaures@gmail.com, daniel.sossa@epitech.eu).
- El acceso al modelo original está sujeto a gating (formulario con nombre, organización, país y uso previsto), con evaluación empresarial limitada a 90 días.
- Riesgo de alucinación: al ser un modelo de 1,24 B parámetros, su capacidad de razonamiento y fidelidad factual es limitada en comparación con modelos mayores; no se recomienda para tareas que exijan alta precisión sin verificación.
- Cobertura lingüística limitada a cuatro idiomas; no se garantiza un rendimiento uniforme entre ellos (el baoulé y el dioula son lenguas de bajos recursos, con posible menor calidad).
- Longitud de contexto no documentada: se desconoce la ventana máxima, lo que dificulta planificar aplicaciones con contextos largos.
- No se especifican sesgos conocidos ni datos de evaluación de seguridad.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad (la propia model card las etiqueta como "for the desperate" o "very low quality"); para producción se recomienda Q4_K_M o superior.
- El modelo base incluye la licencia comunitaria Llama de Meta según el formulario de acceso, lo que añade condiciones adicionales al uso.

## Enlaces

- Repositorio Hugging Face (esta versión): https://huggingface.co/mradermacher/kouman-edge-1b-i1-GGUF
- Modelo base: https://huggingface.co/Tree-AI-lab/kouman-1.0-edge-1B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/kouman-edge-1b-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#kouman-edge-1b-i1-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF

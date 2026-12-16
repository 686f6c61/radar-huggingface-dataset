# mradermacher/luna-v2-GGUF

## Resumen

luna-v2-GGUF es la colección de cuantizaciones en formato GGUF del modelo luna-v2, publicado originalmente por el usuario thetemirbolatov y convertido a GGUF por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 7.615 millones de parámetros (7,6B) orientado, según las etiquetas de la model card, a tareas de finanzas, trading y análisis con niveles de Fibonacci, con soporte declarado para ruso e inglés.

El modelo está pensado para ejecutarse localmente mediante llama.cpp, Ollama u otros runners compatibles con GGUF, y también se ofrecen variantes en formato MLX para hardware Apple Silicon. La relevancia de esta publicación radica en que facilita el despliegue del modelo base en hardware de consumo mediante cuantizaciones que van desde 3,1 GB (Q2_K) hasta 15,3 GB (f16), cubriendo desde GPUs modestas hasta estaciones de trabajo.

La información pública disponible es limitada: la model card del repositorio GGUF no documenta arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido por el uso de transformers y GGUF) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ruso (ru) e ingles (en), segun etiquetas de la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base tambien se distribuye en formato transformers y MLX |

## Arquitectura y entrenamiento

No hay información publicada en la model card sobre la arquitectura interna del modelo (tipo de transformer, número de capas, cabezas de atención, uso de atención lineal o decodificación especulativa). Los metadatos del Hub indican que el modelo base se distribuye con la librería transformers y que existe una variante MLX, lo que es coherente con un transformer estándar de aproximadamente 7,6B de parámetros, pero no se confirma ningún detalle adicional.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Las etiquetas de la model card (finance, trading, fibonacci, russian, miraje-x) sugieren un ajuste orientado a dominios financieros y a la comunidad rusohablante, pero no se aportan detalles sobre el proceso de ajuste. El repositorio GGUF es una conversión estática del modelo base thetemirbolatov/luna-v2 realizada por mradermacher; no se ofrecen cuantizaciones ponderadas con imatrix en el momento de la consulta.

## Capacidades

- Generación de texto conversacional en ruso e inglés, según los idiomas declarados en la model card.
- Etiqueta "conversational" en los metadatos del Hub, lo que indica un formato de diálogo multi-turno.
- Orientación declarada a finanzas, trading y análisis con niveles de Fibonacci (etiquetas de la model card; no se detalla el alcance real de estas capacidades).
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que permite servir el modelo mediante infraestructura de inferencia estándar.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponible.

## Casos de uso

- Análisis de mercados financieros en local: el modelo puede utilizarse para resumir informes, explicar conceptos de trading o generar borradores de análisis técnico con niveles de Fibonacci, ejecutándose íntegramente en hardware propio gracias a las cuantizaciones GGUF de 3 a 8 GB.
- Asistente conversacional bilingüe ruso-inglés: adecuado para aplicaciones de chat que atiendan a usuarios rusohablantes, con despliegue mediante llama.cpp u Ollama en una estación de trabajo o servidor pequeño.
- Prototipado de herramientas financieras internas: integración en scripts o pipelines de análisis donde se necesite generar texto explicativo sobre series de precios o indicadores, sin depender de APIs externas.
- Procesamiento de documentos en entornos con requisitos de privacidad: al ejecutarse en local, permite tratar datos financieros sensibles sin enviarlos a servicios en la nube.
- Evaluación comparativa de modelos de dominio financiero: útil para investigadores que quieran medir el comportamiento de un modelo ajustado a finanzas frente a modelos generalistas del mismo tamaño (7B) en tareas de análisis y generación.
- Despliegue en Apple Silicon mediante MLX: la disponibilidad de una variante MLX del modelo base permite ejecutarlo en Macs con memoria unificada para pruebas y demos locales.
- Generación de texto general en ruso: como modelo de 7,6B cuantizado a Q4_K_M (4,8 GB), puede servir de base para tareas de redacción y resumen en ruso en equipos de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según el tamaño del archivo GGUF y un margen para el contexto):
  - Q2_K (3,1 GB): aproximadamente 4-5 GB de VRAM.
  - Q3_K_S / Q3_K_M / Q3_K_L (3,6-4,2 GB): aproximadamente 5-6 GB.
  - IQ4_XS (4,4 GB) y Q4_K_S / Q4_K_M (4,6-4,8 GB): aproximadamente 6-7 GB.
  - Q5_K_S / Q5_K_M (5,4-5,5 GB): aproximadamente 7-8 GB.
  - Q6_K (6,4 GB): aproximadamente 8-9 GB.
  - Q8_0 (8,2 GB): aproximadamente 10 GB.
  - f16 (15,3 GB): aproximadamente 17-18 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100 o H100 para f16 y para servir en producción con lotes grandes. Cualquier GPU con 6-8 GB de VRAM puede ejecutar Q4_K_M.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6 GB hasta Q8_0 en GPUs de 12 GB o más; f16 requiere 24 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa (requerirían el modelo base en safetensors). Para Apple Silicon, variante MLX del modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (contexto, licencia) del modelo luna-v2, por lo que una comparativa cuantitativa con alternativas de 7B no es posible con rigor. A modo orientativo, los modelos comparables por tamaño serían:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| luna-v2 (base) | ~7,6B | no disponible | no disponible | Hugging Face (thetemirbolatov/luna-v2) |
| luna-v2-GGUF (esta ficha) | ~7,6B | no disponible | no disponible | Hugging Face (mradermacher/luna-v2-GGUF) |
| Alternativas 7B (p. ej. Mistral 7B, Qwen2.5 7B) | ~7B | 32K-128K según modelo | Apache 2.0 en la mayoría | Amplia |

La comparación de rendimiento con esas alternativas no está disponible porque no se han publicado resultados de benchmarks para luna-v2.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta el dataset de entrenamiento ni análisis de sesgos.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 7,6B ajustado a un dominio financiero, conviene validar sus salidas antes de usarlas en decisiones de inversión.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas declarados son ruso e inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: la licencia no está indicada en la información disponible; antes de cualquier uso comercial es imprescindible consultar la model card del modelo base (thetemirbolatov/luna-v2) para verificar los términos.
- Caveats para producción: el repositorio GGUF es una conversión estática sin cuantizaciones ponderadas con imatrix; el autor de la conversión no garantiza su disponibilidad futura. El tamaño del repositorio (68,1 GB) se debe a la suma de todas las variantes.
- Las etiquetas "finance" y "trading" no implican precisión factual en predicciones de mercado; el modelo es un generador de texto, no un sistema de trading.
- No se ha publicado información sobre tool calling ni uso en agentes, por lo que no debe asumirse su soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/luna-v2-GGUF
- Modelo base: https://huggingface.co/thetemirbolatov/luna-v2
- Página de descarga de cuantizaciones del autor: https://hf.tst.eu/model#luna-v2-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

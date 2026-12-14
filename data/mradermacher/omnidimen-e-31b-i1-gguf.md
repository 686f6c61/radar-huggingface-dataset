# mradermacher/OmniDimen-e-31B-i1-GGUF

## Resumen

OmniDimen-e-31B-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo OmniDimen-e-31B, publicada por el usuario mradermacher. El modelo original, desarrollado por OmniDimen, es un transformer de aproximadamente 30.700 millones de parámetros (30,7B) con capacidades multimodales (visión), etiquetado con los idiomas chino e inglés y distribuido bajo licencia MIT. Esta versión concreta no es un modelo nuevo, sino una conversión a formato GGUF diseñada para su uso con llama.cpp y herramientas compatibles, empleando cuantizaciones ponderadas con imatrix para preservar la calidad en rangos bajos de bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B en hardware de consumo, algo imposible con los pesos originales en precisión completa. El repositorio incluye 24 variantes de cuantización que van desde IQ1_S (7,3 GB) hasta Q6_K (25,3 GB), lo que cubre desde configuraciones muy limitadas de VRAM hasta despliegues de mayor fidelidad. El tamaño total del repositorio es de 334,8 GB, aunque el usuario solo descarga la variante que necesite.

No se dispone de información pública sobre la longitud de contexto, la arquitectura interna detallada ni los datos de entrenamiento del modelo base en la información proporcionada. La model card del cuantizador se limita a la mecánica de las cuantizaciones y remite al repositorio estático para los ficheros mmproj necesarios para el procesamiento de visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible) |
| Parámetros totales | 30.697.345.596 (≈30,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas i1/imatrix) |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); pesos originales en el repo base |
| Modelo base | OmniDimen/OmniDimen-e-31B |
| Modalidad | Texto e imagen (modelo de visión; mmproj en repo estático) |
| Tamaño del repositorio | 334,8 GB (conjunto de todas las cuantizaciones) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base OmniDimen-e-31B más allá de su naturaleza transformer y su carácter multimodal (visión). El recuento de parámetros de 30.697.345.596 sugiere un modelo denso de aproximadamente 31B, sin indicios de arquitectura MoE. No se han publicado en la información proporcionada datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación.

Lo que sí está documentado es el proceso de cuantización. mradermacher ha generado cuantizaciones de tipo "i1", es decir, ponderadas mediante un fichero imatrix (matriz de importancia) que se incluye en el repositorio (0,1 GB). Este enfoque permite que las cuantizaciones IQ de bajo bit preserven mejor la calidad que las cuantizaciones estáticas equivalentes. La model card indica además que se trata de un modelo de visión y que los ficheros mmproj, necesarios para el procesamiento de imágenes, se encuentran en el repositorio estático hermano (OmniDimen-e-31B-GGUF), no en este.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del repositorio indica que el modelo está orientado a diálogo multi-turno.
- Procesamiento de imágenes: la model card lo describe explícitamente como modelo de visión, con ficheros mmproj disponibles en el repositorio estático.
- Multilingüismo limitado: soporte declarado de chino e inglés; no se indica soporte de castellano ni de otros idiomas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede desplegarse mediante la infraestructura de endpoints de Hugging Face.
- Ejecución local: al estar en formato GGUF, es compatible con llama.cpp y derivados (Ollama, LM Studio, etc.).
- Tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso o modo "thinking": no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en chino o inglés: gracias a sus cuantizaciones de 7-25 GB, puede desplegarse en una estación de trabajo con GPU de consumo para mantener diálogos multi-turno sin enviar datos a la nube.
- Procesamiento de documentos con imágenes: al ser un modelo de visión, puede emplearse para extraer información de capturas, formularios o figuras, cargando el mmproj del repositorio estático junto con la cuantización elegida.
- Prototipado rápido en llama.cpp: la variedad de cuantizaciones permite iterar entre velocidad (Q4_K_M, 18,8 GB) y calidad (Q6_K, 25,3 GB) según la fase del proyecto.
- Despliegue en entornos con VRAM limitada: la variante IQ2_M (11,0 GB) o IQ3_M (14,5 GB) permite ejecutar un modelo de 31B en GPUs de 12-16 GB, algo inviable con los pesos originales.
- Investigación sobre cuantización: el repositorio incluye el fichero imatrix y 24 variantes, lo que facilita estudios comparativos de degradación de calidad por nivel de bits.
- Evaluación de modelos multimodales en local: útil para equipos que necesitan comparar el comportamiento de un modelo de visión de 31B frente a alternativas más pequeñas sin depender de APIs externas.
- Integración en pipelines de Hugging Face Endpoints: el tag "endpoints_compatible" permite desplegarlo como servicio gestionado si se prefiere no mantener infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (aproximada, incluye overhead de contexto):
  - IQ1_S (7,3 GB): ~8 GB de VRAM.
  - IQ2_M (11,0 GB): ~12 GB de VRAM.
  - IQ3_M (14,5 GB): ~16 GB de VRAM.
  - Q4_K_M (18,8 GB): ~20-22 GB de VRAM.
  - Q5_K_M (21,9 GB): ~24 GB de VRAM.
  - Q6_K (25,3 GB): ~28 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB o H100 para Q6_K con contexto amplio; RTX 3090/4080 (16-24 GB) para IQ3_M e IQ4_XS.
- ¿Cabe en GPU de consumo? Sí: las variantes IQ1 a IQ3 caben en GPUs de 8-16 GB; Q4_K_M y Q5_K_M requieren 24 GB (RTX 3090/4090); Q6_K requiere 24 GB ajustados o GPU profesional.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para visión, es necesario cargar el mmproj del repositorio estático.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la cuantización, la GPU y la longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base (contexto, rendimiento) que permitan una comparativa rigurosa con alternativas de la misma categoría. La información proporcionada no incluye modelos comparables con métricas verificables.

| Modelo | Parámetros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| OmniDimen-e-31B (esta ficha) | ≈30,7B | no disponible | MIT | GGUF (i1) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Visión: los ficheros mmproj no están en este repositorio, sino en el estático; sin ellos, el modelo funciona solo como texto.
- Cuantizaciones extremas: las variantes IQ1_S, IQ1_M e IQ2_XXS degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "mostly desperate". No son recomendables para producción.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar que el modelo base no imponga restricciones adicionales (la model card del cuantizador declara MIT, aunque el modelo original debería confirmarse).
- Alucinación: no hay datos publicados sobre tasas de alucinación ni sobre fases de alineación; en un modelo sin información pública de RLHF, el riesgo es incierto.
- Sesgos: no disponibles; al entrenarse presumiblemente con datos en chino e inglés, es esperable un sesgo cultural hacia esos contextos.
- Contexto: se desconoce la ventana máxima; planificar despliegues con margen y validar empíricamente.
- Producción: al ser una cuantización de terceros, no hay garantía de equivalencia exacta con los pesos originales; para aplicaciones críticas, validar contra el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OmniDimen-e-31B-i1-GGUF
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e-31B
- Repositorio estático (incluye mmproj): https://huggingface.co/mradermacher/OmniDimen-e-31B-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#OmniDimen-e-31B-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/

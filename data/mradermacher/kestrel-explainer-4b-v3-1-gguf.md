# mradermacher/kestrel-explainer-4b-v3.1-GGUF

## Resumen

kestrel-explainer-4b-v3.1-GGUF es la version cuantizada en formato GGUF del modelo udomain/kestrel-explainer-4b-v3.1, un modelo de lenguaje de 4.022 millones de parametros (4B) orientado a tareas de explicacion y conversacion en el ambito del cumplimiento normativo y la privacidad en Hong Kong. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos open source, mientras que el modelo base lo desarrolla udomain. La model card del repositorio cuantizado es escueta y no incluye detalles sobre arquitectura, datos de entrenamiento ni contexto, por lo que buena parte de las especificaciones no estan disponibles.

La relevancia de este modelo radica en su especializacion tematica: las etiquetas hong-kong, pdpo, cap486, pcpd, privacy y compliance apuntan a un modelo afinado para explicar y asistir en materia de proteccion de datos personales conforme a la legislacion de Hong Kong (PDPO, Personal Data (Privacy) Ordinance, Cap. 486, y la PCPD, Privacy Commissioner for Personal Data). Es un caso de modelo pequeno y especializado, empaquetado en GGUF para ejecucion local eficiente.

El repositorio GGUF ofrece 12 variantes de cuantizacion estatica (desde Q2_K de 1,8 GB hasta f16 de 8,2 GB), lo que permite desplegar el modelo en hardware de consumo con requisitos de VRAM moderados. La licencia Apache 2.0 facilita su uso comercial, aunque la falta de documentacion tecnica sobre el modelo base limita la evaluacion rigurosa de sus capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por transformers/GGUF; no confirmado en la model card) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles), zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; el repo GGUF ocupa 36,4 GB en total) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la model card proporcionada. Por el tipo de libreria declarada (transformers) y el formato de cuantizacion (GGUF), se trata con alta probabilidad de un transformer decoder-only de aproximadamente 4B parametros, pero este dato no esta confirmado explicitamente. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o P-DPO (la etiqueta pdpo aparece en el repositorio, lo que podria sugerir un ajuste con esa variante, pero no se detalla).

La model card del repositorio cuantizado es generica y corresponde a la plantilla estandar de mradermacher: no incluye informacion sobre la arquitectura, el entrenamiento ni innovaciones tecnicas del modelo base. Las cuantizaciones son estaticas (no ponderadas/imatrix), segun indica el propio autor, y no habia planes confirmados de publicar variantes ponderadas en el momento de la publicacion. El modelo base es udomain/kestrel-explainer-4b-v3.1, cuya model card no se incluye en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional: el tag conversational y la orientacion a "explainer" sugieren uso en dialogos explicativos.
- Explicacion de conceptos de privacidad y cumplimiento normativo en el contexto de Hong Kong (PDPO, Cap. 486, PCPD).
- Soporte bilingue limitado a ingles y chino (en, zh).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que sugiere integracion con APIs compatibles con OpenAI u otras interfaces estandar.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistencia en consultas sobre la PDPO de Hong Kong: el modelo puede explicar obligaciones de proteccion de datos personales derivadas de la ordenanza Cap. 486, adecuado por su afinacion tematica y su soporte de chino e ingles.
- Formacion interna en cumplimiento: generacion de material explicativo para empleados sobre manejo de datos personales, ejecutable localmente en GGUF por su tamano reducido.
- Chatbot de soporte para equipos de privacidad: conversaciones multi-turno sobre conceptos de la PCPD, con despliegue en infraestructura propia sin enviar datos a terceros.
- Borradores de respuestas a requerimientos de acceso o correccion de datos: el modelo puede redactar borradores en ingles o chino que luego revisa un responsable de cumplimiento.
- Clasificacion y resumen de textos normativos: al ser un modelo pequeno (4B), puede resumir fragmentos de normativa o guias de la PCPD en entornos con recursos limitados.
- Despliegue en edge o portatil para consultas offline: las cuantizaciones Q4_K_S (2,5 GB) permiten ejecutar el modelo en un portatil sin GPU dedicada mediante llama.cpp u Ollama, util para consultas puntuales sin conexion.
- Prototipado rapido de asistentes legales internos: gracias a la licencia Apache 2.0 y al formato GGUF, se puede integrar en pruebas de concepto sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,8 GB
  - Q3_K_M: ~2,2 GB
  - IQ4_XS: ~2,4 GB
  - Q4_K_M: ~2,6 GB
  - Q5_K_M: ~3,0 GB
  - Q6_K: ~3,4 GB
  - Q8_0: ~4,4 GB
  - f16: ~8,2 GB
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 o Q5 (por ejemplo, GTX 1650, RTX 3050, RTX 4060). Para Q8_0 o f16 se recomienda 6-8 GB de VRAM (RTX 3060, RTX 4060 Ti, RTX 4070). No se requieren A100 ni H100 para un modelo de este tamano.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 4-8 GB de VRAM, y en CPU con suficiente RAM para las variantes mas pequenas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. El tag endpoints_compatible sugiere integracion con APIs estilo OpenAI.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable con modelos de la misma categoria (explicadores especializados en privacidad y cumplimiento de Hong Kong). Se indican alternativas genericas de tamano similar, pero sin datos de rendimiento comparables:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kestrel-explainer-4b-v3.1 (este) | 4B | no disponible | Apache 2.0 | Especializado en PDPO/PCPD, en/zh |
| Modelos genericos de 3-4B (p. ej. familia Llama 3.2 3B, Qwen2.5 3B) | 3-4B | variable (hasta 128K en algunos) | variable | Proposito general, sin especializacion normativa; datos no verificados en esta ficha |
| Modelos especializados legales de 7B+ | 7B+ | variable | variable | Mayor coste de hardware; no comparables directamente por tamano |

La comparativa detallada no esta disponible por falta de benchmarks publicados del modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al estar entrenado para el contexto normativo de Hong Kong y en ingles/chino, puede tener sesgos culturales y juridicos especificos de esa jurisdiccion.
- Riesgo de alucinacion: como todo modelo de 4B, puede generar referencias normativas incorrectas o citas inexactas de la PDPO; no debe usarse como asesoramiento legal sin revision humana.
- Limitacion de idioma: solo soporta ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada: se desconoce la ventana real, lo que dificulta planificar conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas; conviene revisar la model card de udomain/kestrel-explainer-4b-v3.1.
- Las cuantizaciones son estaticas y no ponderadas; el autor advierte que las variantes Q3_K_M y similares tienen menor calidad, y que f16 es "overkill" para este tamano.
- No hay garantia de soporte ni mantenimiento: el repositorio tiene 0 likes y la model card es una plantilla generica, lo que sugiere escasa validacion por parte de la comunidad.
- El tag pdpo sugiere un posible ajuste con P-DPO, pero no se documenta su efecto en el comportamiento del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/kestrel-explainer-4b-v3.1-GGUF
- Modelo base: https://huggingface.co/udomain/kestrel-explainer-4b-v3.1
- Pagina de resumen del autor para este modelo: https://hf.tst.eu/model#kestrel-explainer-4b-v3.1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests

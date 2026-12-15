# Anvi15/Anvi15

## Resumen

Anvi15/Anvi15 es un repositorio de Hugging Face cuyo contenido publicado no es un modelo de IA, sino la tarjeta de perfil profesional de Anvi Gogia, estudiante de grado de Computer Science (especialidad en IA y Machine Learning) en Chitkara University (Patiala, India). El README recoge su biografía, enlaces a GitHub, LinkedIn, LeetCode y Hugging Face, etiquetas de intereses, proyectos destacados y una tabla de modelos publicados, entre los que figura un clasificador tabular denominado student-performance-dnn.

No se ha publicado ninguna arquitectura de red neuronal, configuración de pesos, tokenizador ni artefacto de inferencia asociado al identificador Anvi15/Anvi15. El repositorio no declara pipeline, licencia, idiomas ni tipos de cuantización, y no registra descargas ni interacciones en el momento de la consulta. Por tanto, no es evaluable como modelo de lenguaje, visión o multimodal.

Su relevancia es, por tanto, únicamente documental: sirve como ejemplo de repositorio de Hugging Face utilizado como página de perfil personal y no como ficha técnica de un modelo desplegable. Cualquier evaluación de capacidades, rendimiento o requisitos de hardware debe realizarse sobre los modelos reales referenciados (por ejemplo, student-performance-dnn), no sobre este identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF, DPO u otras). El README del repositorio describe el perfil académico y profesional del autor, con etiquetas de intereses como speech-recognition, whisper, transformers, quantization, gguf, agents, pytorch, tensorflow, scikit-learn, fastapi, face-recognition, edge-ai, on-device-inference, privacy, system-design y dsa, pero esas etiquetas no corresponden a un modelo concreto asociado a este identificador.

El único modelo con arquitectura descrita en la tarjeta es student-performance-dnn, un clasificador tabular Keras MLP de 4.547 parámetros entrenado sobre el dataset UCI Student Performance, con tres niveles de riesgo académico. Se trata de un artefacto distinto, alojado en otro repositorio, y no del modelo Anvi15/Anvi15.

## Capacidades

- No se ha documentado ninguna capacidad de generación de texto, razonamiento, código, matemáticas, visión o audio para este identificador.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado soporte multilingüe.
- No se ha documentado ninguna capacidad especial (modo de razonamiento, visión, audio u otras).
- El repositorio expone únicamente contenido descriptivo del perfil del autor y enlaces a proyectos externos.

## Casos de uso

- Consulta de perfil profesional: el repositorio puede utilizarse como tarjeta de presentación en Hugging Face para acceder a los enlaces de GitHub, LinkedIn, LeetCode y a los proyectos del autor; es adecuado porque el README está estructurado como currículum con tablas y enlaces verificables.
- Descubrimiento de proyectos de código abierto: a través de la sección de proyectos destacados se puede localizar código fuente en GitHub (Resume Doctor, Vortex HTTP Server, Restock.ai, Mandate, ADEP 2.0) para revisar implementaciones de agentes, servidores HTTP en C++17 o pipelines RAG offline.
- Localización de modelos tabulares del mismo autor: la tabla de modelos enlaza a student-performance-dnn, útil para quien busque un clasificador de riesgo académico con métricas publicadas (86,92 % de exactitud, 0,929 de ROC-AUC en el conjunto de test de 130 estudiantes).
- Evaluación de la Space Resume Doctor: el repositorio enlaza a una Space pública que ejecuta un agente supervisor con cuatro herramientas (parse_resume, redact_pii, score_ats, match_jd) en modo mock offline, útil como demostración de trazas de agente sin claves en la nube.
- Referencia para prácticas de privacidad en IA: la descripción de proyectos como Mandate (RAG offline en entorno air-gapped con auditoría encadenada por hash) sirve como ejemplo de diseño de sistemas con requisitos de privacidad estrictos.
- Seguimiento de candidaturas o colaboraciones: el repositorio incluye correo de contacto y perfiles públicos, por lo que puede emplearse para localizar al autor ante propuestas de investigación o colaboración.
- No es adecuado para ninguno de los casos de uso propios de un modelo de lenguaje (generación, resumen, traducción, código, agentes conversacionales), ya que no existe un artefacto de modelo asociado a este identificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento presente en la tarjeta pertenece a otro repositorio, student-performance-dnn, y se refiere a un clasificador tabular, no al identificador Anvi15/Anvi15:

| Metrica | Valor |
|---|---|
| Exactitud exacta (test, 130 estudiantes) | 86,92 % |
| Exactitud dentro de un nivel | 100 % |
| ROC-AUC | 0,929 |
| Baseline Random Forest | 90,77 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos ni arquitectura publicados para este identificador.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable, al no haber artefacto de inferencia.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables.
- Latencia y throughput estimados: no disponibles.

Para el modelo student-performance-dnn (Keras MLP de 4.547 parámetros), el requisito de cómputo sería mínimo y ejecutable en CPU, pero se trata de un artefacto distinto y no se dispone de datos de latencia o throughput publicados.

## Comparativa con modelos similares

No disponible. No existe una categoría de modelos comparable porque el identificador Anvi15/Anvi15 no corresponde a un modelo de IA, sino a una tarjeta de perfil. La comparación con modelos de lenguaje o multimodales de tamaño similar carece de sentido al no haber parámetros, contexto ni licencia que contrastar.

## Limitaciones y advertencias

- El repositorio no contiene un modelo desplegable: no hay pesos, configuración, tokenizador ni pipeline asociados al identificador Anvi15/Anvi15.
- La licencia no está declarada, por lo que no puede asumirse ningún permiso de uso comercial o redistribución.
- Los idiomas soportados no están declarados; el contenido del README está en inglés.
- No hay datos de entrenamiento, sesgos ni evaluación de riesgos, al no existir modelo.
- El README incluye datos de contacto personales (correo electrónico y perfiles públicos); su uso debe limitarse a fines legítimos de contacto profesional.
- Riesgo de confusión: el identificador puede aparecer en búsquedas como si fuera un modelo; conviene verificar siempre la presencia de archivos de pesos y de una model card técnica antes de integrarlo en cualquier pipeline.
- El contenido de la tarjeta se actualizó por última vez el 24 de noviembre de 2026 según los metadatos; la información de proyectos y enlaces puede quedar desactualizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Anvi15/Anvi15
- Perfil del autor en Hugging Face: https://huggingface.co/Anvi15
- Modelo student-performance-dnn: https://huggingface.co/Anvi15/student-performance-dnn
- Space Resume Doctor: https://huggingface.co/spaces/Anvi15/resume-doctor
- GitHub del autor: https://github.com/Anvi-g
- Repositorio Resume Doctor: https://github.com/Anvi-g/resume_doctor
- Repositorio Vortex HTTP Server: https://github.com/Anvi-g/vortex-http-server
- Repositorio Restock.ai: https://github.com/Anvi-g/restock.ai
- Repositorio Mandate: https://github.com/Anvi-g/banking
- Repositorio ADEP 2.0: https://github.com/Allen203060/ADEP2.0
- LinkedIn: https://linkedin.com/in/anvi-gogia
- LeetCode: https://leetcode.com/u/Anvi_gogia101/
- Correo de contacto: gogiaanvi@gmail.com

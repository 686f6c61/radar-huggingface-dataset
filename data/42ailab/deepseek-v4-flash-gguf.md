# 42ailab/DeepSeek-V4-Flash-GGUF

## Resumen

DeepSeek-V4-Flash es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek-AI, con 286.000 millones de parametros totales y aproximadamente 13.000 millones activos por token. La version documentada aqui corresponde al lanzamiento oficial del 31 de julio de 2026 (DeepSeek-V4-Flash-0731), que sustituye a la vista previa de abril y mejora de forma sustancial las capacidades agenticas y de programacion. Su caracteristica mas destacable es una ventana de contexto de un millon de tokens, pensada para procesar documentos o bases de codigo completos en una sola pasada.

El repositorio `42ailab/DeepSeek-V4-Flash-GGUF` no contiene pesos: es un espejo de documentacion de la cuantizacion GGUF realizada por antirez (Salvatore Sanfilippo) con guia imatrix, publicada originalmente en `antirez/deepseek-v4-gguf`. Los dos builds GGUF (aproximadamente 80,76 GB y 90,89 GB) superan el limite duro de 50 GB por fichero de Hugging Face, por lo que 42ailab los replica byte a byte en ModelScope para descargas desde China continental y los integra en el motor 42model.

Su relevancia actual radica en que permite ejecutar un modelo de escala frontier completamente en local sobre un equipo personal de gama alta (por ejemplo, un Mac de 128 GB con disco externo rapido), sin nube, sin coste por token y manteniendo datos sensibles en la maquina. La licencia del modelo y de la cuantizacion es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida comprimida |
| Parametros totales | 286.000 millones (286B) |
| Parametros activos | aproximadamente 13.000 millones por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | GGUF de 2 bits (q2, ~80,76 GB) y GGUF mixta q2-q4 (~90,89 GB); cuantizacion guiada por imatrix |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (los pesos no se alojan en este repositorio; ver enlaces) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 286B de parametros totales y unos 13B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Segun el material oficial citado en la model card, incorpora una atencion hibrida que combina dos mecanismos de atencion comprimida para reducir de forma marcada el coste de computo y memoria en contextos muy largos, ademas de mejoras en la propagacion de senales entre capas y en la optimizacion del entrenamiento.

El preentrenamiento se realizo sobre 32 billones (32T) de tokens, seguido de dos etapas de post-entrenamiento. La cuantizacion local corre a cargo de antirez mediante imatrix (matriz de importancia) en dos niveles: un tier q2 de aproximadamente 81 GB, el mas agresivo y con menor requisito de memoria (96 GB o mas), y un tier q2-q4 de aproximadamente 91 GB, que conserva mayor precision en las capas criticas y ofrece mejor calidad (128 GB o mas).

## Capacidades

- Generacion de texto conversacional (etiqueta `chat`) y modo de razonamiento (etiqueta `reasoning`).
- Razonamiento de multiples pasos y capacidad agentica reforzada en la version 0731.
- Programacion y tareas de codigo, con mejoria sustancial respecto a la vista previa de abril segun la model card.
- Comprension de documentos largos gracias a la ventana de un millon de tokens: lectura de un libro o de una base de codigo completa en una sola pasada.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion 100 % local en el motor 42model sobre macOS, sin dependencia de la nube.
- No se documentan en la informacion disponible capacidades de vision, audio ni soporte explicito de tool calling o function calling.

## Casos de uso

- Analisis de documentacion legal o medica sensible: el modelo procesa expedientes completos de hasta un millon de tokens en local, de modo que los datos no salen de la maquina, lo que encaja con escenarios que no pueden enviarse a la nube.
- Revision de bases de codigo completas: con contexto de un millon de tokens puede cargar un repositorio entero y responder preguntas de arquitectura, dependencias o refactorizaciones sin fragmentar el codigo.
- Asistente de programacion offline: la mejora agentica y de codigo de la version 0731 lo hace adecuado para tareas de generacion y correccion de codigo en entornos aislados o sin conectividad.
- Investigacion y analisis de textos largos en ingles o chino: resumen, extraccion de entidades y preguntas sobre libros o informes extensos en una sola pasada.
- Desarrollo de prototipos con requisitos de privacidad: equipos que necesitan un modelo frontier sin coste por token ni fuga de datos hacia terceros.
- Evaluacion local de modelos MoE de gran escala: util para investigadores que quieran medir el impacto de la cuantizacion q2 frente a q2-q4 en tareas de razonamiento y codigo.
- Despliegue en entornos con conectividad restringida o en China continental: el espejo en ModelScope facilita la descarga directa de los GGUF sin depender de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la evaluacion publica oficial de DeepSeek para los datos del modelo base, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 96 GB o mas para el tier q2 (~81 GB); 128 GB o mas para el tier q2-q4 (~91 GB).
- Equipo de referencia citado: Mac de 128 GB con disco externo rapido; el modelo esta empaquetado para el motor 42model en macOS.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.); requiere equipos de gama alta con memoria unificada o servidores con multiples aceleradores.
- Opciones de despliegue: motor 42model (un clic), y en general cualquier runtime compatible con GGUF; la model card no detalla otros runtimes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio modelo se posiciona frente a modelos frontier propietarios alojados en la nube, de los que se diferencia por su ejecucion local y su licencia MIT.

## Limitaciones y advertencias

- Build experimental en fase beta: para caber en memoria de consumo se usa cuantizacion agresiva de bajo bit, por lo que la calidad de salida es inferior a la de las versiones oficiales de precision completa y alojadas.
- Los ficheros son muy grandes (80-91 GB) y solo un numero reducido de equipos de gama alta puede ejecutarlos; hay que evaluar el hardware frente a los requisitos de memoria.
- Este repositorio no contiene pesos: es solo documentacion; los pesos deben obtenerse de antirez/deepseek-v4-gguf o del espejo en ModelScope.
- Cobertura linguistica limitada a ingles y chino.
- Riesgo de alusionacion no cuantificado en la informacion disponible; conviene validar salidas en produccion.
- Sesgos conocidos no documentados en la informacion proporcionada.
- La licencia MIT permite uso comercial, pero la cuantizacion introduce degradacion de calidad que debe tenerse en cuenta antes de desplegar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/42ailab/DeepSeek-V4-Flash-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Cuantizacion original de antirez: https://huggingface.co/antirez/deepseek-v4-gguf
- Espejo en ModelScope: https://modelscope.cn/models/42ailab/DeepSeek-V4-Flash-GGUF
- Motor 42model: https://42model.com
- Sitio de 42ailab: https://42ailab.com

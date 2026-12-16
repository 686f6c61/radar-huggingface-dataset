# EMT-Aerospace-Technologies/ANTARES-3.1-Supernova-GGUF

## Resumen

ANTARES 3.1 Supernova es un modelo multimodal de razonamiento desarrollado por EMT Aerospace Technologies (Italia y Estados Unidos), especializado en ambitos STEM, investigacion y desarrollo, y sectores criticos y de doble uso. Acepta texto e imagenes como entrada y genera texto, con soporte para modo razonamiento (etiquetas think) y modo directo, tool calling y salida JSON estructurada, en ingles e italiano.

La distribucion publicada en Hugging Face es una conversion a GGUF de los pesos completos, con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y una longitud de contexto de hasta 262.144 tokens (32.768 por defecto en Ollama). El modelo esta pensado para ejecutarse integramente en hardware local, y se distribuye con cuantizaciones desde IQ4_XS hasta Q8_0, ademas de un encoder de vision en F16.

Su relevancia actual radica en combinar razonamiento extendido, vision y tool calling en un unico modelo de tamano medio-alto, con pesos en formato GGUF listos para llama.cpp y Ollama, y una licencia permisiva para uso comercial sin regalias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal texto-imagen; no se detalla si es transformer denso o MoE) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (32.768 por defecto en Ollama) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q8_0; encoder de vision en F16 (mmproj) |
| Idiomas soportados | ingles, italiano |
| Licencia | ANTARES Open Model License (uso comercial gratuito y sin regalias); componentes base bajo Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj separado para vision) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, atencion, si hay mezcla de expertos, ni el numero de capas o dimensiones). Se sabe que es un modelo multimodal que procesa texto e imagenes y genera texto, con un encoder de vision distribuido como fichero `mmproj-f16.gguf` de 0,9 GB, lo que indica una arquitectura de tipo vision-language con proyector de vision separado.

Respecto al entrenamiento, la informacion disponible indica que EMT Aerospace Technologies desarrollo el modelo a partir de un modelo abierto publicado bajo Apache License 2.0; los componentes originales conservan esa licencia y los cambios de EMT se documentan en el fichero NOTICE. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Si se confirma el soporte de modo razonamiento con etiquetas think y modo directo, seleccionable mediante los parametros `think` en la API o `--think` en la CLI.

## Capacidades

- Generacion de texto en ingles e italiano.
- Razonamiento en modo Expert (etiquetas think activadas), recomendado para matematicas, codigo y problemas complejos; y modo Fast (razonamiento desactivado) para conversacion y respuestas breves.
- Comprension de imagenes (entrada image-text-to-text): analisis de documentos tecnicos, planos y figuras.
- Tool calling / function calling, con ejemplo documentado de llamada a funciones via API de Ollama.
- Salida en JSON estructurado.
- Capacidades orientadas a STEM: matematicas, ingenieria, desarrollo de software y analisis de documentacion tecnica.
- Ejecucion local completa en Windows, Linux y macOS, con soporte para GPU NVIDIA y AMD, Apple Silicon y CPU.
- Muestreo recomendado: temperature 0.6, top_p 0.95.

## Casos de uso

- Asistencia general y estudio: el modelo gestiona conversaciones multi-turno en ingles e italiano con un contexto de hasta 262.144 tokens, adecuado para resumir apuntes, explicar conceptos STEM y mantener hilos largos de preguntas y respuestas.
- Desarrollo de software: con tool calling y modo razonamiento, puede integrarse en asistentes de programacion que invocan funciones externas (ejecucion de tests, consulta de repositorios) y generar codigo con razonamiento paso a paso.
- Analisis de documentacion tecnica y planos: al aceptar imagenes, permite extraer informacion de figuras, esquemas y documentos de ingenieria; la propia model card advierte de verificar dimensiones leidas de planos.
- Automatizacion con agentes: el soporte de function calling y salida JSON estructurada facilita pipelines de agentes multi-paso que llaman a APIs y devuelven resultados parseables.
- Atencion al cliente en italiano e ingles: el modo Fast ofrece respuestas breves y de baja latencia para conversacion, con despliegue local que evita enviar datos a terceros.
- Investigacion y prototipado en sectores criticos: pensado para entornos de investigacion, industria y educacion donde se requiere ejecucion en hardware propio y control de los datos; no debe usarse como componente de seguridad en sistemas criticos sin revision profesional.
- Generacion de informes tecnicos: combinando vision y contexto largo, puede resumir documentacion extensa y producir borradores en JSON o texto plano para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria recomendada segun cuantizacion (con contexto de 32K):
  - IQ4_XS (15,5 GB): 24 GB en GPU / 32 GB en Apple Silicon.
  - Q4_K_M (17,0 GB, recomendada por defecto): 24 GB en GPU / 32 GB en Apple Silicon.
  - Q5_K_M (19,6 GB): 32 GB en GPU / 48 GB en Apple Silicon.
  - Q8_0 (29,0 GB): 48 GB en GPU / 64 GB en Apple Silicon.
  - Encoder de vision mmproj-f16: 0,9 GB adicionales.
- Cabe en GPU de consumo de gama alta: una RTX 4090 (24 GB) puede ejecutar IQ4_XS y Q4_K_M con contexto de 32K; Q5_K_M y Q8_0 requieren GPUs de 32-48 GB o superiores (A100 40/80 GB, H100, o configuraciones multi-GPU).
- Opciones de despliegue: Ollama (version 0.40.22 o posterior), llama.cpp (`llama-server` con `--jinja` y `-ngl 99`), y etiquetas especificas por cuantizacion en Ollama (`3.1-iq4_xs`, `3.1-q4_k_m`, `3.1-q5_k_m`, `3.1-q8_0`).
- Compatibilidad: Windows, Linux y macOS; GPU NVIDIA y AMD, Apple Silicon y CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (multimodal, ~27 B, contexto largo, GGUF) con modelos abiertos de vision-lenguaje de tamano comparable, pero no se aportan cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| ANTARES 3.1 Supernova | ~27,3 B | hasta 262.144 tokens | ANTARES Open Model License (comercial, sin regalias) | GGUF | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede producir informacion inexacta; hay que verificar hechos, codigo, calculos y dimensiones leidas de planos.
- Conocimiento limitado a los datos de entrenamiento (sin fecha de corte publicada).
- Cobertura linguistica restringida a ingles e italiano; no se garantiza calidad en otros idiomas.
- Restriccion de uso critico: no debe emplearse como componente de seguridad ni para decisiones sin revision de un profesional cualificado en sistemas de aviacion, espacio, nuclear, medico u otros sistemas criticos; prohibido su uso para disenar armas.
- Licencia: comercial, gratuita y sin regalias, pero las redistribuciones deben incluir copia de la licencia y el aviso "Licensed by EMT Aerospace Technologies S.r.l. under the ANTARES Open Model License". La licencia no concede derechos sobre la marca ANTARES ni su logotipo; los modelos derivados no pueden llamarse ANTARES ni presentarse como avalados por EMT.
- Componentes heredados de un modelo base Apache 2.0: deben conservarse las licencias y avisos originales (ficheros LICENSE-APACHE-2.0 y NOTICE).
- El responsable del despliegue asume la responsabilidad de implementar las salvaguardas necesarias para su caso de uso.
- El contexto por defecto en Ollama es de 32.768 tokens, muy inferior al maximo de 262.144; para aprovechar el contexto completo hay que configurarlo explicitamente y disponer de memoria suficiente.

## Enlaces

- Hugging Face: https://huggingface.co/EMT-Aerospace-Technologies/ANTARES-3.1-Supernova-GGUF
- Licencia: https://huggingface.co/EMT-Aerospace-Technologies/ANTARES-3.1-Supernova-GGUF/blob/main/LICENSE
- Licencia Apache 2.0 de componentes base: https://huggingface.co/EMT-Aerospace-Technologies/ANTARES-3.1-Supernova-GGUF/blob/main/LICENSE-APACHE-2.0
- NOTICE: https://huggingface.co/EMT-Aerospace-Technologies/ANTARES-3.1-Supernova-GGUF/blob/main/NOTICE
- Web del modelo: https://emtantares.com
- Web del desarrollador: https://emtaerospacetechnologies.com
- Contacto: info@emtaerospacetechnologies.com

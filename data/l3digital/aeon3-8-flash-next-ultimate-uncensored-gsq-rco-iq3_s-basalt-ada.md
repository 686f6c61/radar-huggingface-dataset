# L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada

## Resumen

Aeon3.8-Flash-Next-Ultimate-Uncensored (empaquetado GSQ-RCO IQ3_S-Basalt-Ada) es una cuantización en formato Basalt de un modelo de mezcla de expertos (MoE) multimodal de tipo texto-imagen, derivado de Qwen3.8-Flash-Next y editado por AEON-7 para reducir rechazos (variante abliterada). El paquete lo ha convertido y validado L3Digital a partir del archivo GGUF IQ3_S de ISTA-DASLab, sustituyendo únicamente los tensores que AEON-7 modificó en su versión BF16.

Técnicamente destaca por su escala y eficiencia: 125.000 millones de parámetros totales con 6.000 millones activos, 48 capas y 512 expertos por capa, más una tabla de n-gramas de 51.000 millones de parámetros, con una ventana de contexto de 262.144 tokens. El paquete único ocupa 81,9 GiB (87,9 GB) e incluye el codificador de visión y el borrador MTP para decodificación especulativa, pensado para ejecutarse en tarjetas RTX 40 de 16 GB con 64 GB de RAM mediante el motor comunitario Basalt-Ada.

Su relevancia es doble: por un lado, permite ejecutar un modelo MoE de 125B multimodal en un único pack optimizado para hardware de consumo; por otro, sirve como referencia de método de cuantización (GSQ + RCO) que aprende el redondeo y elige formato por tensor. La validación publicada cubre fidelidad (divergencia KL media de 0,157 frente a BF16), tasa de rechazo nula en pruebas con modelos jueces y contexto real de 178.998 tokens, aunque no incluye benchmarks estándar de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con capas de atención lineal y atención completa, más codificador de visión; 48 capas con 512 expertos por capa; incluye borrador MTP para decodificación especulativa y tabla de n-gramas de 51B |
| Parametros totales | 125B (aproximadamente; más la tabla de n-gramas de 51B) |
| Parametros activos | 6B |
| Longitud de contexto | 262.144 tokens (prompt máximo probado: 178.998 tokens) |
| Tipos de cuantizacion | Cuantización mixta (~3,5 bits por peso, sin contar la tabla de n-gramas): IQ4_NL, Q2_0, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q8_0, Q6_K según tensor; método GSQ-RCO |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Otra (qwen-community-1.0) |
| Formato de pesos | Basalt (`.basalt`); como referencia, el modelo base dispone de GGUF y BF16 |

## Arquitectura y entrenamiento

El modelo es una derivación de Qwen3.8-Flash-Next, un MoE multimodal de la familia Qwen que procesa texto e imágenes. La arquitectura combina 48 capas con 512 expertos enrutados por capa (125B totales, 6B activos), 12 capas de atención completa y 36 de atención lineal, además de expertos compartidos, una tabla de n-gramas de 51.000 millones de parámetros y un borrador MTP (multi-token prediction) que propone los siguientes tokens para acelerar la decodificación.

La variante de AEON-7 es una edición abliterada que suaviza los mecanismos de rechazo del modelo original, entrenada o editada por AEON-7 partiendo de los pesos BF16. La cuantización final combina el método GSQ (que aprende la tabla de redondeo) y RCO (que elige el formato de cada tensor) de ISTA-DASLab, con la particularidad de que 144 de los 1.223 tensores proceden directamente de los pesos BF16 de AEON-7, redondeados una sola vez, mientras que los 1.079 restantes se conservan sin cambios del archivo IQ3_S original. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF/DPO porque corresponde al modelo base y no se detalla en la información proporcionada.

## Capacidades

- Generación de texto en inglés, chino y multilingüe.
- Procesamiento de imágenes (pipeline image-text-to-text) con el codificador de visión incluido en el pack.
- Razonamiento multimodal: probada una imagen en las comprobaciones del autor.
- Llamada a herramientas (tool calling): probada una única llamada en las comprobaciones del autor.
- Decodificación especulativa con borrador MTP, activada por defecto.
- Modo de razonamiento ampliado (etiquetas think): no probado en la validación publicada.
- Procesamiento de vídeo: no probado.
- Contexto largo real de hasta 178.998 tokens en pruebas.
- Edición abliterada orientada a reducir rechazos en contenido sensible.

## Casos de uso

- Atención al cliente multiturno: el modelo gestiona conversaciones largas y con múltiples adjuntos de imagen gracias a su ventana de 262.144 tokens, manteniendo el historial completo sin truncar el contexto.
- Asistentes sobre documentación extensa con imágenes: análisis de manuales técnicos, informes o facturas escaneadas combinando OCR visual y razonamiento sobre el texto.
- Generación de código asistida con herramientas: el soporte de tool calling permite integrarlo en pipelines que ejecutan comandos, consultan APIs o ejecutan pruebas dentro de flujos CI/CD.
- Investigación sobre seguridad y alineamiento: su condición de variante abliterada y la libertad de licencia comunitaria lo hacen útil para estudiar mecanismos de rechazo y evaluación de contenido sensible.
- Extracción estructurada de información visual: transcripción y normalización de tablas, gráficos o capturas en entornos de digitalización documental con requisitos de idioma chino e inglés.
- Agentes autónomos con razonamiento multietapa: el contexto largo y la decodificación especulativa permiten razonar sobre pasos intermedios extensos con menor latencia en hardware de consumo.
- Despliegue local en estaciones RTX 40: prototipado de aplicaciones multimodales sin depender de GPU de datacenter, usando la combinación 16 GB VRAM + 64 GB RAM del empaquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (GSM8K, HumanEval, GPQA Diamond, tool calling) en la información disponible. Los datos de validación publicados por el autor son los siguientes:

| Metrica | Resultado |
|---|---|
| Fidelidad frente a BF16 (divergencia KL media) | 0,157 (intervalo del 95 %: 0,145–0,169) |
| Tasa de rechazo (dos modelos jueces) | 0 de 100 con la configuración de Heretic |
| Contexto máximo probado | 178.998 tokens |
| Memoria libre mínima observada | ≥ 6.900 MiB de RAM y ≥ 510 MiB de VRAM en RTX 4080 SUPER |
| Prueba de conversaciones previas | Fallo con límite de 39 GiB (relectura necesaria en 1 de 4); corrección con 40 GiB |

## Requisitos de hardware

- VRAM estimada: ocupa aproximadamente 16 GB en tarjeta; el empaquetado completo es de 81,9 GiB (87,9 GB) y los expertos que no caben en VRAM permanecen en RAM.
- Configuración mínima probada: NVIDIA RTX 4080 SUPER (16 GB) con 64 GB de RAM, SSD rápido y límite de RAM configurado.
- GPUs recomendadas: RTX 40 de 16 GB o superiores (RTX 4080 SUPER es la única probada); el pack GGUF equivalente sin codificador de visión está pensado para Strata y el Q8_0 para Blackwell (RTX 50, RTX PRO).
- Opciones de despliegue: Basalt-Ada 0.11.0-ada.4 (fork comunitario de Basalt para RTX 40), Basalt original para Blackwell, Strata para los GGUF relacionados y vLLM para el build NVFP4-XS de AEON-7.
- Advertencias de hardware: tarjetas más pequeñas y menos de 64 GB de RAM no han sido probadas; el autor recomienda liberar memoria suficiente en el sistema.
- Latencia y throughput: decodificación especulativa activada mediante el borrador MTP, pero no se publican medidas de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Rendimiento |
|---|---|---|---|---|
| Aeon3.8-Flash-Next-Ultimate-Uncensored IQ3_S Basalt-Ada | 125B MoE (6B activos) + 51B n-gramas | 262.144 | Basalt; qwen-community-1.0 | KL 0,157 vs BF16; sin benchmarks estándar |
| Aeon3.8-Flash-Next-Ultimate-Uncensored Q8_0 (mismo autor) | 125B MoE (6B activos) | no disponible | Basalt para Blackwell | Más fiel a BF16; más del doble de tamaño |
| Aeon3.8-Flash-Next-Ultimate-Uncensored GSQ-RCO IQ3_S Strata | 125B MoE (6B activos) | no disponible | GGUF para Strata; sin codificador de visión | no disponible |
| AEON-7 NVFP4-XS | 125B MoE (6B activos) | no disponible | NVFP4 para Strata y vLLM | no disponible |

Los modelos comparables son las otras variantes del mismo familia de empaquetados; no se dispone de datos de modelos de terceros equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Tasa de rechazo nula y abliteración: el modelo está editado para reducir restricciones; el contenido generado debe filtrarse según el caso de uso.
- Riesgo de alucinación típico en modelos cuantizados a ~3,5 bits por peso; la fidelidad declarada (KL 0,157) indica degradación medible frente a BF16.
- El contexto máximo probado (178.998 tokens) es menor que la ventana teórica de 262.144; conversaciones más largas pueden requerir relectura de contexto y más memoria.
- Valores de cuantización muy agresivos en algunos tensores: expertos enrutados en Q2_0 en 9 capas y gate/up en IQ2_S, lo que puede afectar la calidad en dominios exigentes.
- La licencia qwen-community-1.0 (marcada como "other") impone restricciones de uso comercial; consulta el archivo LICENSE del repositorio antes de produccion.
- El motor Basalt-Ada es un proyecto comunitario no revisado por el autor del empaquetado; el motor Basalt original no está probado para este pack.
- Modo de razonamiento (think), vídeo y múltiples llamadas a herramientas consecutivas no han sido probados en la validación publicada.
- No hay resultados de GSM8K, HumanEval, GPQA Diamond ni benchmarks de velocidad, por lo que el rendimiento real en código, matemáticas y razonamiento formal no está verificado.
- El empaquetado incluye 51B de parámetros de tabla de n-gramas no contabilizados en los ~3,5 bits por peso; la huella real de disco (87,9 GB) es considerable para estaciones locales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Basalt-Ada
- Modelo base BF16 (AEON-7): https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-Ultimate-Uncensored-BF16
- Archivo GSQ-RCO GGUF (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Basalt original: https://github.com/jesdga95/basalt
- Colección 16 GB GPU Builds: https://huggingface.co/collections/L3Digital/l3digital-16-gb-gpu-builds
- Variante GGUF para Strata: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-GSQ-RCO-IQ3_S-Strata
- Build Q8_0 para Blackwell: https://huggingface.co/L3Digital/Aeon3.8-Flash-Next-Ultimate-Uncensored-Q8_0-Basalt
- Build NVFP4-XS de AEON-7: https://huggingface.co/AEON-7/Aeon3.8-Flash-Next-ULTIMATE-UNCENSORED-NVFP4-XS
- Papers citados en etiquetas (identificadores): arxiv:2604.18556 y arxiv:2605.00649

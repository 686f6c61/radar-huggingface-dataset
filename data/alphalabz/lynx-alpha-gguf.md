# alphalabz/LYNX-ALPHA-GGUF

## Resumen
LYNX-ALPHA-GGUF es la versión cuantizada en formato GGUF del modelo LYNX-ALPHA, desarrollado por alphalabz (Rabnoor Singh / Alpha Labz). Se trata de un modelo de generación de texto de aproximadamente 8.950 millones de parámetros, derivado de la familia Qwen3.5 según las etiquetas del repositorio, y especializado en dominios de seguridad ofensiva y defensiva: red teaming, pentesting, OSINT, análisis de malware, blue team y detección.

Su relevancia práctica radica en que comprime el modelo base a 5,63 GB en cuantización Q4_K_M, lo que permite ejecutarlo en GPUs de 6 GB de VRAM o incluso en CPU mediante llama.cpp, Ollama o LM Studio. El modelo está publicado sin censura ("uncensored") y con licencia Apache 2.0, lo que facilita su integración en pipelines de seguridad sin restricciones de uso comercial.

El repositorio GGUF incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q8_0) y documenta el coste de cuantización medido frente a la versión fp16 del modelo base, con pérdidas de 1 a 2 puntos en benchmarks de ciberseguridad y conocimiento general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, según etiquetas del repo; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados en el GGUF; 4.096 recomendados en Q4_K_M para caber en 6 GB |
| Tipos de cuantizacion | Q4_K_M (5,63 GB), Q5_K_M (6,47 GB), Q8_0 (9,53 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna más allá de la etiqueta `qwen3.5`, que indica que el modelo base LYNX-ALPHA se construye sobre la familia Qwen3.5. Los metadatos de conversión mencionan `block_count=32` y 427 tensores, además de una cabeza de predicción multi-token que se excluyó durante la conversión a GGUF. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La model card documenta un proceso de conversión con control estructural previo (verificación de bloques y tensores) y pruebas de dígitos sobre el propio GGUF. También menciona un modo de razonamiento con etiquetas think que el autor recomienda desactivar (`-rea off` o `"think": false`) para el uso habitual, y advierte de que el parámetro `repeat-penalty` debe fijarse en 1.15 porque con 1.0 el modelo entra en bucles de repetición.

## Capacidades
- Generación de texto y conversación multi-turno en inglés.
- Redacción de reglas Sigma válidas en YAML, con estructura correcta e identificadores de técnicas reales.
- Explicación de mecánicas de explotación: SSRF, Kerberoasting, UAF, buffer overflow.
- Metodología OSINT: reconocimiento pasivo, mapeo de infraestructura, harvesting de correos.
- Ingeniería de detección: consultas Splunk, lógica de eventos de Windows.
- Razonamiento blue team: por qué funciona un control y cómo falla.
- Hardening defensivo: SSH, Active Directory, logging, segmentación.
- Triage: comportamiento de beacons, extracción de TTPs, razonamiento sobre IOCs.
- Identificadores ATT&CK de técnica padre (los sub-técnicas pueden derivar, según el propio autor).
- Informes largos de más de 4.000 caracteres sin bucles de repetición (con repeat-penalty 1.15).
- Modo de razonamiento con etiquetas think, desactivable.
- No se documenta soporte de tool calling, visión ni audio.

## Casos de uso
- Generación de reglas Sigma para SIEM: el modelo produce YAML válido con IDs de técnica ATT&CK, útil para equipos SOC que necesitan borradores rápidos de detección que luego se revisan y despliegan.
- Laboratorios de red teaming: redacción de guiones de explotación y explicaciones de mecánicas (SSRF, Kerberoasting, UAF) en entornos controlados, aprovechando que el modelo no aplica rechazos por contenido ofensivo.
- Análisis de malware y triage de incidentes: extracción de TTPs y razonamiento sobre IOCs a partir de descripciones de comportamiento de beacons, con la ventaja de ejecutarse localmente en una GPU de 6 GB sin enviar datos sensibles a la nube.
- Reconocimiento OSINT pasivo: generación de metodologías de mapeo de infraestructura y harvesting de correos para auditorías autorizadas.
- Ingeniería de detección en Splunk: construcción de consultas y lógica de correlación de eventos de Windows para equipos blue team.
- Hardening y revisión de configuraciones: propuestas de endurecimiento de SSH, Active Directory, segmentación de red y logging, con explicación del motivo de cada control.
- Asistente local de documentación de seguridad: redacción de informes largos (más de 4.000 caracteres) sin bucles de repetición, desplegable en estaciones de trabajo con GPU modesta o en CPU.
- Formación y concienciación: generación de escenarios y explicaciones de técnicas de ataque para entrenamiento interno de equipos defensivos.

## Benchmarks y rendimiento
La model card incluye una comparativa entre la versión fp16 del modelo base y la cuantización Q4_K_M, medida con el mismo harness, los mismos prompts y decodificación greedy:

| Benchmark | fp16 | Q4_K_M | Diferencia |
|---|---:|---:|---:|
| CyberMetric-2000 (500) | 90,8 % | 89,6 % | −1,2 |
| MMLU `computer_security` (100) | 82,0 % | 80,0 % | −2,0 |
| MMLU `high_school_computer_science` (100) | 87,0 % | 85,0 % | −2,0 |
| MMLU `elementary_mathematics` (100) | 76,0 % | 74,0 % | −2,0 |

El autor indica que la pérdida de 1 a 2 puntos es el coste habitual de los pesos de 4 bits y que los resultados quedan dentro del intervalo de confianza del modelo base. También señala que Q4_K_M reduce un rechazo adicional (de 5/12 a 4/12). No se publican resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada: 6 GB para Q4_K_M con contexto de 4.096 tokens; 8–12 GB para Q5_K_M; 12 GB o más para Q8_0.
- GPU recomendadas: cualquier GPU con 6 GB o más para Q4_K_M (por ejemplo, RTX 2060, RTX 3060, RTX 4060); 8–12 GB para Q5_K_M; 12 GB o más para Q8_0 (RTX 3060 12 GB, RTX 4070, RTX 4080, A100, H100).
- Cabe en GPU de consumo: sí, en Q4_K_M desde 6 GB de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/alphalabz/LYNX-ALPHA-GGUF:Q4_K_M`), LM Studio; el repositorio incluye la etiqueta `endpoints_compatible`.
- Parámetros de inferencia recomendados: `-ngl 99 -c 4096 -np 1 --temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.15`, con razonamiento desactivado (`-rea off` o `"think": false`).
- Tokens de parada: `<|im_end|>` y `<|endoftext|>`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LYNX-ALPHA-GGUF (Q4_K_M) | ~8,95 B | 262k declarados (4k recomendado en Q4) | Apache 2.0 | GGUF | Especializado en seguridad ofensiva/defensiva, sin censura |
| LYNX-ALPHA (fp16) | ~8,95 B | 262k | Apache 2.0 | safetensors (modelo base) | Versión sin cuantizar del mismo modelo; referencia de benchmarks |
| Modelos Qwen3.5 de tamaño similar | no disponible | no disponible | no disponible | no disponible | El repo etiqueta el modelo como derivado de Qwen3.5, pero no se detallan alternativas comparables en la información disponible |

No se dispone de datos de benchmarks de terceros ni de comparativas con otros modelos de seguridad en la información proporcionada.

## Limitaciones y advertencias
- Deriva de identificadores: el propio autor advierte de que los números CVE, los nombres de sub-técnicas ATT&CK y las cadenas de versión pueden ser incorrectos aunque la explicación circundante sea correcta. Los identificadores ATT&CK de técnica padre son más fiables que los de sub-técnica.
- Riesgo de alucinación en detalles técnicos concretos (IDs, versiones, herramientas), por lo que requiere verificación humana en contextos de producción.
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Contexto: aunque el GGUF declara 262k tokens, el autor recomienda no superar el contexto que la VRAM soporte; en Q4_K_M con 6 GB se recomienda `-c 4096`, y contextos mayores requieren más KV cache.
- Parámetros obligatorios: `repeat-penalty` debe ser 1.15; con 1.0 el modelo repite una frase hasta el límite. El modo de razonamiento con etiquetas think debe desactivarse para uso habitual.
- Contenido sin censura: el modelo está etiquetado como "uncensored" y orientado a seguridad ofensiva; su despliegue debe restringirse a entornos autorizados y con controles de uso.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad sobre el contenido generado en aplicaciones de seguridad.
- No se documenta soporte de tool calling, visión ni audio, lo que limita su uso en pipelines de agentes que requieran esas capacidades.

## Enlaces
- Repositorio GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Modelo base: https://huggingface.co/alphalabz/LYNX-ALPHA
- Logo del modelo: https://huggingface.co/alphalabz/LYNX-ALPHA/resolve/main/assets/lynx-logo.png

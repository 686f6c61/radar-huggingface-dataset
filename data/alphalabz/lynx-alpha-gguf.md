# alphalabz/LYNX-ALPHA-GGUF

## Resumen

LYNX-ALPHA-GGUF es la versión cuantizada en formato GGUF de LYNX-ALPHA, un modelo de lenguaje de 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) desarrollado por Alpha Labz (Rabnoor Singh). Está construido sobre una base Qwen3.5 y especializado en tareas de seguridad ofensiva y defensiva: red teaming, penetration testing, OSINT, análisis de malware, ingeniería de detección y razonamiento de blue team con referencias a MITRE ATT&CK.

La relevancia de esta release radica en su empaquetado para consumo local: el archivo Q4_K_M ocupa 5,63 GB y cabe en una GPU de 6 GB de VRAM, lo que permite ejecutar un modelo de casi 9.000 millones de parámetros en hardware de consumo mediante llama.cpp, Ollama o LM Studio. El modelo base declara una ventana de contexto de 262.000 tokens heredada del checkpoint original, aunque la configuración validada por el autor para Q4_K_M es de 4.096 tokens.

La licencia es Apache 2.0, el modelo está etiquetado como "uncensored" y solo declara soporte para inglés. El repositorio acumula 3.748 descargas y 5 likes desde su creación el 22 de octubre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5; 32 bloques, 427 tensores) |
| Parámetros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens declarados en el GGUF; 4.096 tokens en la configuración validada para Q4_K_M |
| Tipos de cuantización | Q4_K_M (5,63 GB), Q5_K_M (6,47 GB), Q8_0 (9,53 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en fp16 en alphalabz/LYNX-ALPHA |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con 32 bloques y 427 tensores, derivada de Qwen3.5. El checkpoint base incluye una cabeza de predicción multi-token que fue eliminada durante la conversión a GGUF: el autor documenta un control estructural ("conversion gate") que verifica `block_count=32` y ausencia de bloques fantasma antes de cuantizar. El modelo dispone de un interruptor de razonamiento (etiquetas think) que el autor recomienda desactivar en la configuración validada (`-rea off` o `"think": false`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo es "uncensored" y que la cuantización Q4_K_M reduce una negativa adicional respecto al fp16 (de 5/12 a 4/12 en su batería de pruebas de rechazo). Los parámetros de muestreo validados son temperature 0,6, top-p 0,95, top-k 20 y repeat-penalty 1,15 (obligatorio, ya que con 1,0 el modelo repite una frase hasta el límite). Los tokens de parada son `<|im_end|>` y `<|endoftext|>`.

## Capacidades

- Generación de reglas Sigma en YAML válido, con estructura correcta e identificadores de técnicas reales.
- Explicación de mecánicas de explotación: SSRF, Kerberoasting, UAF, buffer overflow.
- OSINT: reconocimiento pasivo, mapeo de infraestructura, metodología de recolección de correos.
- Ingeniería de detección: consultas Splunk y lógica de eventos de Windows.
- Redacción de informes largos (más de 4.000 caracteres) sin bucles de repetición.
- Referencias a identificadores padre de MITRE ATT&CK de forma fiable.
- Razonamiento de blue team: por qué funciona un control y cómo falla.
- Hardening defensivo: SSH, Active Directory, logging y segmentación.
- Triaje: comportamiento de beacons, extracción de TTPs y razonamiento sobre IOCs.
- Modo de razonamiento conmutable mediante etiquetas think.
- Generación de texto conversacional y follow-up multi-turno.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponibles.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Redacción de reglas Sigma para SIEM: el modelo genera YAML válido con identificadores de técnicas ATT&CK reales, lo que permite a un equipo de detección prototipar reglas antes de validarlas en el SIEM. Es adecuado porque el autor reporta corrección estructural en este formato incluso tras cuantización 4-bit.
- Análisis de malware y triaje de incidentes: extracción de TTPs, razonamiento sobre comportamiento de beacons y clasificación de IOCs en un flujo local sin enviar muestras ni telemetría a servicios en la nube, gracias a que el Q4_K_M cabe en 6 GB de VRAM.
- Ejercicios de red team y formación en penetration testing: explicación de mecánicas de explotación (SSRF, Kerberoasting, UAF) en entornos de laboratorio aislados, con la ventaja de ejecutarse completamente en local.
- Ingeniería de detección en Splunk: traducción de hipótesis de amenaza a consultas Splunk y lógica de eventos de Windows, útil para equipos blue team que necesitan borradores rápidos antes de la revisión humana.
- Mapeo de superficie de ataque y OSINT pasivo: generación de metodologías de reconocimiento pasivo y mapeo de infraestructura para informes de evaluación, aprovechando la ventana de contexto declarada de 262k tokens para consolidar hallazgos extensos.
- Hardening y revisión de configuración defensiva: propuesta de controles para SSH, Active Directory, logging y segmentación de red, con explicación del motivo por el que cada control funciona y de sus modos de fallo.
- Generación de informes técnicos extensos: redacción de documentos de más de 4.000 caracteres sin bucles de repetición cuando se aplica repeat-penalty 1,15, adecuado para entregables de auditoría.

## Benchmarks y rendimiento

El autor publica resultados comparando fp16 con Q4_K_M (decodificación greedy, mismo harness):

| Benchmark | fp16 | Q4_K_M | Diferencia |
|---|---:|---:|---:|
| CyberMetric-2000 (500 preguntas) | 90,8 % | 89,6 % | -1,2 |
| MMLU `computer_security` (100) | 82,0 % | 80,0 % | -2,0 |
| MMLU `high_school_computer_science` (100) | 87,0 % | 85,0 % | -2,0 |
| MMLU `elementary_mathematics` (100) | 76,0 % | 74,0 % | -2,0 |

No se han publicado resultados de benchmarks frente a modelos comparables (MMLU completo, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6 GB para Q4_K_M (5,63 GB de pesos); 8-12 GB para Q5_K_M (6,47 GB); 12 GB o más para Q8_0 (9,53 GB).
- GPU recomendadas: el autor indica que Q4_K_M cabe en GPUs de 6 GB y permite ejecución en CPU; Q5_K_M apunta a GPUs de 8-12 GB; Q8_0 a 12 GB o más. No se especifican modelos concretos como RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o más con Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio. Comando de referencia para llama.cpp: `-ngl 99 -c 4096 -np 1 --temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.15`.
- Latencia y throughput: no disponible.
- Nota de contexto: la ventana declarada es 262k, pero elevar `-c` por encima de lo que soporta la VRAM requiere más KV cache y rompe el objetivo de 6 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras alternativas.

| Modelo | Parámetros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| LYNX-ALPHA-GGUF | 8,95 B | 262k declarado / 4.096 validado | Apache 2.0 | GGUF | CyberMetric-2000 89,6 % (Q4_K_M) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Deriva de identificadores: el autor advierte de que los números de CVE, los nombres de sub-técnicas de ATT&CK y las cadenas de versión son a veces incorrectos aunque la explicación circundante sea correcta. Requiere validación humana en producción.
- Riesgo de alucinación en datos factuales y verificación de referencias técnicas antes de usar en informes entregables.
- `repeat-penalty=1.15` es obligatorio: con 1,0 el modelo repite una frase hasta el límite. No hacerlo degrada severamente la calidad.
- Soporte exclusivo de inglés; no hay evidencia de buen rendimiento en otros idiomas.
- Modelo etiquetado como "uncensored": reduce rechazos, lo que aumenta el riesgo de contenido sensible en dominios de seguridad ofensiva. Su uso debe restringirse a entornos autorizados y de cumplimiento legal.
- La ventana de contexto declarada de 262k no equivale a la configuración validada (4.096 tokens); el rendimiento más allá de 4.096 no está respaldado por pruebas del autor en esta release.
- Licencia Apache 2.0: permisiva para uso comercial, pero la responsabilidad del uso en actividades ofensivas recae en el operador; no hay cláusulas específicas de uso aceptable en la información proporcionada.
- No hay datos de tool calling, agentes o multimodalidad verificados en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphalabz/LYNX-ALPHA-GGUF
- Modelo base: https://huggingface.co/alphalabz/LYNX-ALPHA
- Logo/imagen: https://huggingface.co/alphalabz/LYNX-ALPHA/resolve/main/assets/lynx-logo.png
- Papers, blogs, repositorios y demos adicionales: no disponible

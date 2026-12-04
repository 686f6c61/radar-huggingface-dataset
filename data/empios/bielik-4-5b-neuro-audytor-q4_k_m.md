# empios/bielik-4.5b-neuro-audytor-q4_k_m

## Resumen

Bielik-4.5B Neuro-Symbolic Legal Auditor (Q4_K_M) es una cuantización GGUF de 4 bits de un ajuste fino del modelo polaco Bielik-4.5B-v3.0-Instruct, desarrollado por Paweł Włodarczyk (CodeWorks). El modelo no está pensado para funcionar de forma aislada, sino como el componente neural de un pipeline neuro-simbólico de auditoría de contratos en polaco: el modelo propone interpretaciones de cláusulas y el sistema simbólico (un compilador estatutario en Python, `weryfikuj_przepis`, que implementa Rules-as-Code) verifica de forma determinista los resultados.

El ajuste se realizó mediante 150 pasos de DAPO-GRPO (sin KL, con `r=32`, `alpha=32`, `beta=0.0`, `G=4`) usando el compilador simbólico como recompensa verificable, sin anotaciones legales humanas. El objetivo es el precribado local de contratos bajo normativa polaca y el reglamento europeo de IA (EU AI Act), con garantías de claves JSON exactas mediante esquemas GBNF planos y lógica de tres valores de Kleene (K3) para los veredictos.

Con 4.757.260.288 parámetros y un peso de 2,88 GB en Q4_K_M, es un modelo pequeño y desplegable en una única GPU de consumo (probado en una RTX 3090 con llama.cpp). Su relevancia actual radica en demostrar que el RL con recompensa verificable (RLVR) sobre un modelo base de 4,5B puede igualar en precisión a un prompting cuidado del modelo base, reducir latencia de inferencia (1,51x) y aportar garantías deterministas de formato y aritmética que un LLM puro no ofrece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Bielik-4.5B-v3.0-Instruct); no disponible el detalle interno exacto |
| Parametros totales | 4.757.260.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de referencia en llama.cpp; no se especifica el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 2,88 GB); no se documentan otras variantes en la informacion disponible |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `speakleash/Bielik-4.5B-v3.0-Instruct`, un transformer decoder-only de 4,5B parámetros entrenado por SpeakLeash y ACK Cyfronet AGH para polaco. Sobre esa base se aplicó un ajuste fino con DAPO-GRPO (variante de GRPO sin término KL) durante 150 pasos, lo que equivale a 0,25 épocas sobre el conjunto de entrenamiento. La recompensa no proviene de anotaciones humanas ni de un modelo juez, sino de un compilador estatutario determinista en Python (`weryfikuj_przepis`) que implementa las reglas legales como código (Rules-as-Code) y devuelve una señal verificable de corrección.

La innovación técnica central es el acoplamiento neuro-simbólico: el modelo genera propuestas de interpretación y redacción de reemplazo, mientras el compilador simbólico valida la lógica de tres valores de Kleene (K3) y la aritmética de las cláusulas. En inferencia se fuerza el formato con esquemas GBNF planos por regla (una clave ASCII exacta por regla), lo que elimina la deriva de nombres de clave en polaco (del 50,0-54,2% al 100,0% de claves ASCII exactas) sin provocar fallos de asignación de `$defs` en C++. El pipeline completo incluye además una fase de "Verify-the-Redline" sobre las cláusulas de reemplazo propuestas.

## Capacidades

- Generación de texto en polaco orientada a análisis de cláusulas contractuales y normativa.
- Auditoría de contratos dentro del pipeline neuro-simbólico: clasificación de cláusulas y propuesta de redlines.
- Salida estructurada garantizada mediante esquemas GBNF planos por regla (claves JSON ASCII exactas).
- Razonamiento con lógica de tres valores de Kleene (K3) para veredictos: cumple, incumple, indeterminado.
- Detección de hechos faltantes mediante la etiqueta `WYMAGA_UZUPELNIENIA_FAKTOW` (requiere completar hechos).
- Resolución de referencias cruzadas entre artículos y apartados (`§ X / ust. Y`) en documentos completos.
- Filtrado de cláusulas neutras (88,6% de filtrado en el benchmark de documentos completos).
- No se documentan capacidades de tool calling genérico, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Precribado de contratos de procurement público: el modelo procesa PDFs de `gov.pl` (probado con 4 documentos, 74 páginas, 528 unidades en 167,3 s) y señala cláusulas potencialmente problemáticas para revisión humana, filtrando el 88,6% de cláusulas neutras.
- Auditoría de contratos de TI: en un contrato de 14 páginas redujo los falsos positivos de 8 a 0 mediante resolución de referencias cruzadas, lo que lo hace adecuado para revisiones preliminares de contratos tecnológicos.
- Verificación de cláusulas numéricas: con un 100,0% de precisión en reglas numéricas gracias al compilador determinista, sirve para validar importes, plazos y penalizaciones.
- Cumplimiento del EU AI Act: las etiquetas del modelo y su enfoque Rules-as-Code permiten usarlo como herramienta de apoyo técnico en la evaluación de conformidad documental.
- Asistencia a equipos legales internos: genera redlines (cláusulas de reemplazo) que el equipo jurídico revisa, con una validez legal exploratoria del 70,8% frente al 54,2% del base.
- Despliegue local en estaciones de trabajo: al pesar 2,88 GB y caber en una RTX 3090, permite auditorías confidenciales sin enviar contratos a la nube.
- Integración en CI/CD documental: el servidor `llama-server` con esquemas GBNF planos permite automatizar comprobaciones de plantillas contractuales en pipelines internos.

## Benchmarks y rendimiento

Resultados medidos en una única RTX 3090 con llama.cpp, Q4_K_M y `temp=0.0`, según la model card:

| Metrica | Resultado |
|---|---|
| Precisión de claves JSON exactas (GBNF plano) | 100,0% (frente a 50,0-54,2% sin esquema) |
| Precisión híbrida de veredicto, in-distribution (N=120) | 91,7% (frente a 71,7% en Mode A; p < 0,0001) |
| Precisión híbrida OOD (N=48) | 91,7% (compilador 89,6%; reglas numéricas 100,0%) |
| Precisión híbrida frente a base con buen prompting | 91,7% vs 91,7% (p = 1,00) |
| Latencia Mode C | 1.488 ms vs 2.243 ms del base (1,51x más rápido; p < 10^-20) |
| Validez legal en auditoría exploratoria de 96 redlines | 70,8% vs 54,2% del base (p = 0,34) |
| Pipeline documento completo (16 reglas, sin oráculo) | 100,0% recall de routing (22/22); 90,9% precisión K3 (20/22) |
| Corpus de cláusulas abusivas PAC/UOKiK (28 cláusulas) | 40,0% recall; 69,2% especificidad segura |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para los pesos Q4_K_M (2,88 GB) más overhead de contexto; con 4K de contexto cabe holgadamente en 6-8 GB.
- GPU probada: RTX 3090 (24 GB), con `-ngl 99` y `-c 4096`.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.), aunque no se han publicado pruebas específicas en esas tarjetas.
- Despliegue: llama.cpp (`llama-server`), endpoints compatibles; no se documenta soporte nativo de vLLM, TGI u Ollama en la información disponible.
- Latencia: 1.488 ms por operación en Mode C sobre RTX 3090; throughput no disponible.
- El pipeline completo requiere además el compilador Python `weryfikuj_przepis` y los esquemas GBNF planos; sin ellos se pierden las garantías de claves exactas y la verificación aritmética.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-4.5B Neuro-Symbolic Legal Auditor (Q4_K_M) | 4,76B | 4.096 (config. referencia) | Neuro-simbólico, RLVR, polaco legal | Apache 2.0 | GGUF en HF |
| speakleash/Bielik-4.5B-v3.0-Instruct | 4,5B | no disponible | LLM instructivo general en polaco | Apache 2.0 | HF |
| Modelos legales polacos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base muestra paridad en precisión de veredicto híbrido (91,7% ambos) pero ventaja en latencia (1,51x) y en validez legal de redlines (70,8% vs 54,2%) para el modelo ajustado. No se dispone de datos de otros modelos legales polacos en la información proporcionada.

## Limitaciones y advertencias

- No constituye asesoramiento legal: es una herramienta de precribado y soporte técnico; toda cláusula marcada, consulta de hechos faltantes y cláusula de reemplazo debe verificarla un `radca prawny` o `adwokat`.
- Rendimiento limitado en cláusulas B2C no codificadas: en el corpus PAC/UOKiK solo alcanza 40,0% de recall y 69,2% de especificidad segura, con problemas en inversiones complejas de roles (p. ej. art. 827 § 1 k.c.).
- Dependencia del pipeline: ejecutarlo de forma aislada sin esquemas GBNF planos ni el compilador `weryfikuj_przepis` pierde las garantías de claves exactas y la comprobación aritmética determinista.
- Idioma: solo polaco; no se documenta soporte multilingüe.
- Contexto limitado a 4.096 tokens en la configuración de referencia, lo que puede requerir troceado en documentos largos.
- Riesgo de alucinación en las cláusulas de reemplazo propuestas (validez legal exploratoria del 70,8%, con p = 0,34, sin significación estadística frente al base).
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/empios/bielik-4.5b-neuro-audytor-q4_k_m
- Modelo base: https://huggingface.co/speakleash/Bielik-4.5B-v3.0-Instruct
- Preprint (Zenodo, registro 24833816): https://zenodo.org/records/24833816
- Repositorio del pipeline, compilador y benchmarks: https://github.com/empios/polish-neuro-symbolic-contract-auditor
- Sitio del autor (CodeWorks): https://codeworks-it.pl

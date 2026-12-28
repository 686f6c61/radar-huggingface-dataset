# Frontal-Lobe/bicameral-os-qwen25-05b-lora

## Resumen
El adaptador LoRA Bicameral OS para Qwen2.5-0.5B-Instruct es un artefacto de investigación de fase 1.1 entrenado en CPU, publicado por Frontal-Lobe. No es un modelo completo, sino un adaptador de rango 8 en formato GGUF F16 de apenas 2,17 MB que se aplica sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Se ha entrenado con 1.260 episodios sintéticos de llamadas al sistema del núcleo Concurrent CP/M-86 y MP/M-II para la arquitectura Bicameral OS de GEM v2.7.0.

El problema que aborda es la metacognición operacional: el adaptador busca que el modelo base reconozca sus propios errores y ajuste su nivel de confianza. Su relevancia es fundamentalmente metodológica, ya que el propio autor documenta que sin bloqueo gramatical GBNF el adaptador sufre colapso de formato (0% de validez BNF y 21 de 24 errores sobreconfiados). Los resultados con el bloqueo gramatical determinista muestran 100% de validez sintáctica y una precisión exacta de 4/24 frente a 2/24 del modelo base, diferencia no significativa (p = 0.50).

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 8 sobre Qwen2.5-0.5B-Instruct (transformer) |
| Parámetros totales | No disponible (adaptador de 2.170.368 bytes; parámetros del base no verificados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | F16 (GGUF LoRA); admite cuantización del modelo base en GGUF |
| Idiomas soportados | No disponibles (heredados de Qwen2.5-0.5B-Instruct) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA F16) |
| Base | Qwen/Qwen2.5-0.5B-Instruct |
| Librería | gguf |
| Integridad | SHA-384: 3cb685a8...3bb7178c |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de rango 8 sobre Qwen2.5-0.5B-Instruct, cuantizado a F16 en un único fichero GGUF de 2.170.368 bytes. Se entrenó en CPU con 1.260 episodios sintéticos de llamadas al sistema del núcleo Concurrent CP/M-86 y MP/M-II. El entrenamiento corresponde a una fase 1.1; el autor planifica una fase 2 con escalado multi-época en GPU de 24 GiB.

El sistema completo asocia el adaptador con una arquitectura Bicameral OS de GEM v2.7.0, formada por un bloqueo gramatical determinista GBNF y un mecanismo Halbwachs de control C99 «Core-3 zero-heap». El bloqueo gramatical GBNF es obligatorio para obtener salida con formato válido. El autor clasifica el artefacto como investigación no clínica y de solo asesoría.

## Capacidades
- Generación de texto sobre el dominio de llamadas al sistema de Concurrent CP/M-86 y MP/M-II.
- Estructuración de salida mediante gramática GBNF determinista (no funciona de forma fiable sin ella).
- Metacognición operacional: reducción de errores sobreconfiados (21/24 -> 1/24) cuando se aplica el bloqueo.
- Generación de llamadas al sistema en formato válido (100% de validez BNF con el bloqueo).
- Capacidades generales heredadas de Qwen2.5-0.5B-Instruct (no específicamente evaluadas en el adaptador).
- No dispone de modo thinking, visión ni audio documentados.

## Casos de uso
- Investigación de metacognición en LLM: permite estudiar la calibración de confianza y la detección de errores sobreconficados con un modelo y adaptador pequeños, reproducible en CPU.
- Prototipado de sistemas con restricciones de formato exacto: combinado con GBNF, se puede usar para generar llamadas al sistema o comandos con sintaxis garantizada.
- Educación y reproducción de papers: sirve para reproducir los experimentos del preprint Bicameral OS y sus pruebas SymPy en equipos modestos.
- Generación de llamadas al sistema en emuladores CP/M-86 o MP/M-II: el adaptador se entrenó específicamente sobre ese dominio, útil para definir trazas de sistema en entornos emulados.
- Evaluación de sincronización con cuantificación y bloqueo de gramática: útil para desarrolladores que construyen pipelines GBNF sobre modelos pequeños.
- Fase de investigación para sistemas robustos: sirve de base a la fase 2 del autor para escalar el entrenamiento y validar la metodología en modelos mayores.
- Verificación de integridad: el hash SHA-384 permite auditar ficheros en pipelines de investigación.

## Benchmarks y rendimiento
| Métrica | Adaptador con GBNF | Base (Qwen2.5-0.5B-Instruct) |
|---|---|---|
| Validez sintáctica (BNF) | 100,0 % | No disponible |
| Validez sintáctica sin GBNF | 0 % | No disponible |
| Errores sobreconficados (Phi_4 >= 0.85) | 21/24 sin bloqueo -> 1/24 con bloqueo | No disponible |
| Precisión exacta | 4/24 | 2/24 |
| Significación | p = 0,50 (bajo poder estadístico) | — |

Los resultados del autor indican que la mejora no es estadísticamente significativa con la muestra actual; la evaluación es de bajo poder estadístico y se realizó en CPU con 0.5B.

## Requisitos de hardware
- VRAM estimada: el adaptador ocupa solo 2,17 MB; el modelo base de 0.5B en F16 requiere aproximadamente 1-2 GB de VRAM (estimación según tamaño del base), y menos en cuantizaciones GGUF de 4 bits.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más sirve; el propio autor lo entrenó en CPU.
- Cabe en GPU de consumo: sí (RTX 3060, 4060, o incluso iGPU con memoria suficiente).
- Opciones de despliegue: GGUF con llama.cpp; el autor indica `pip install llm-research-dashboard==2.7.0` y `gem-dashboard os-llm --quickstart` como quickstart.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Base / tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Bicameral OS LoRA (este) | LoRA sobre Qwen2.5-0.5B | No disponible | Apache-2.0 | Adaptador de dominio CP/M-86, requiere GBNF |
| Qwen2.5-0.5B-Instruct | 0.5B | 32.768 tokens (según ficha oficial de Qwen; no verificada aquí) | Apache-2.0 | Modelo base, uso general |
| Adaptadores LoRA por dominio | Variable | Heredado del base | Variable | Dependen del bloqueo de formato |

No hay otros modelos estrictamente comparables documentados en la información disponible.

## Limitaciones y advertencias
- Sin bloqueo GBNF el adaptador produce colapso de formato (0% de validez BNF).
- Alto índice de errores sobreconficados sin el gate Halbwachs (21/24).
- Resultados sin significación estadística (p = 0,50; muestra muy pequeña, evaluación en CPU).
- Entrenado sobre dominio muy estrecho: llamadas al sistema de Concurrent CP/M-86 y MP/M-II.
- No es un modelo de producción; el autor lo califica de artefacto de investigación fase 1.1.
- Licencia Apache-2.0 permite uso comercial, pero el autor establece avisos de ámbito no clínico (advisory_only=True, sin autorización de acción clínica).
- Idiomas soportados no documentados explícitamente; hereda los del base, pero no se ha evaluado su comportamiento multilingüe.
- No se han verificado los recuentos de parámetros del modelo base; no se debe inferir el tamaño de pesos a partir de ellos.

## Enlaces
- Hugging Face: https://huggingface.co/Frontal-Lobe/bicameral-os-qwen25-05b-lora
- Paper y 6 pruebas SymPy: https://github.com/Nicholas-Michael-Kloster/bicameral-llm-os
- GEM Workbench y kernel C99: https://github.com/Nicholas-Michael-Kloster/LLM-Research-Dashboard
- Benchmarks de metacognición operacional (76 pruebas SymPy): https://github.com/Nicholas-Michael-Kloster/Operational-Metacognition-Research

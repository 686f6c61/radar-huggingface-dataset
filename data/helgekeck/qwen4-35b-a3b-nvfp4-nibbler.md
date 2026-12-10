# HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler

## Resumen

Qwen4-35B-A3B-NVFP4-Nibbler es un fichero de pesos cuantizados, no un modelo autónomo. Lo publica HelgeKeck como complemento para Nibbler, un servidor de inferencia específico para Qwen4-35B-A3B sobre la GPU integrada NVIDIA N1X. El checkpoint base, RadixArk/Qwen4-35B-A3B-NVFP4, mantiene los expertos MoE en 4 bits (NVFP4) pero deja en 16 bits las capas de atención, las proyecciones de atención lineal (GDN) y los expertos compartidos. Este repositorio aporta esas capas densas también cuantizadas a 4 bits.

El objetivo es reducir los bytes leídos por token generado, lo que acelera la inferencia en un hardware limitado por ancho de banda de memoria como es una GPU de portátil. No se puede cargar por sí solo: requiere el checkpoint base en un commit concreto y el servidor Nibbler, que decide en tiempo de ejecución qué matrices usa en 4 bits y cuáles relee del checkpoint y ejecuta en 8 bits.

La relevancia es acotada pero clara para quien opera Nibbler en Windows 11 sobre Arm con N1X: permite bajar el coste de memoria por token sin degradar de forma medible la distribución de salida, según la puerta de calidad del propio autor. Fuera de ese entorno, el fichero no tiene utilidad práctica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuantizacion NVFP4 de las capas densas de un transformer MoE con atencion lineal (GDN); el modelo subyacente es Qwen4-35B-A3B |
| Parametros totales | 35B (modelo base); el fichero contiene 780 tensores de capas densas |
| Parametros activos | A3B (aprox. 3B activos, modelo base MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (valores E2M1, escalas E4M3 cada 16 valores, una escala FP32 por matriz); GPTQ con orden de activacion estatico |
| Idiomas soportados | no disponibles (el corpus de calibracion incluye texto en aleman y chino, ademas de ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`dense-nvfp4.safetensors`, 764.667.344 bytes) |

## Arquitectura y entrenamiento

El fichero no entrena un modelo nuevo: cuantiza a 4 bits las 150 matrices densas del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4, que originalmente permanecen en 16 bits (atención, proyecciones de atención lineal GDN y expertos compartidos). El método combina una búsqueda ponderada por Hessiano sobre los códigos de escala E4M3 y una pasada GPTQ con orden de activación estático sobre bloques fijos de 16 valores naturales, con damping 0.1.

Los Hessianos se recogen con el propio forward de Nibbler (`tests/gate/w4_calib`) sobre dos mitades de un corpus de calibración de 1.075.808 tokens en 422 documentos. La composición es: biblioteca estándar de Python (107.604 tokens, PSF-2.0), temas de pydoc (39.769), código de Nibbler (91.988, MIT), documentación de Nibbler (63.964, MIT) y texto generado por el propio modelo (772.483 tokens) a partir de unas 300 prompts, con tareas de agente con tool calls, código en 10 lenguajes, think-then-code, fragmentos cortos, prosa, alemán y chino. El formato de chat de Qwen4 se aplica con los tokens especiales parseados.

## Capacidades

- El fichero en sí no aporta capacidades nuevas: hereda las del checkpoint Qwen4-35B-A3B al que acompaña.
- Generación de texto, razonamiento y código en el modelo subyacente, con modo think-then-code documentado en el corpus.
- Soporte de tool calling y tareas de agente (el corpus de calibración incluye 226.414 tokens de tareas de agente con llamadas a herramientas).
- Código en 10 lenguajes distintos según la composición del corpus de calibración.
- Capacidades multilingües parciales evidenciadas por la calibración en alemán (51.136 tokens) y chino (74.072 tokens).
- No es un modelo cargable de forma autónoma: solo funciona dentro de Nibbler.

## Casos de uso

- Inferencia local en portátil con NVIDIA N1X: Nibbler usa este fichero para reducir los bytes leídos por token generado, lo que se traduce en mayor velocidad en un entorno limitado por ancho de banda de memoria. Es el escenario para el que se diseñó.
- Despliegue en Windows 11 sobre Arm con GPU N1X: el instalador de Nibbler coloca el fichero en `models\w4\dense-nvfp4.safetensors` y verifica su SHA-256, de modo que el usuario no manipula los pesos manualmente.
- Servir Qwen4-35B-A3B con presupuesto de memoria ajustado: al cuantizar también las capas densas, se libera espacio frente al checkpoint base, que las mantiene en 16 bits.
- Generación de código asistida en local: el corpus de calibración incluye código en 10 lenguajes y tareas think-then-code, lo que orienta la cuantización hacia ese tipo de salida.
- Tareas de agente con tool calling en local: la calibración dedica 226.414 tokens a tareas de agente con llamadas a herramientas, lo que busca preservar la calidad en ese flujo.
- Reproducción de la puerta de calidad: el autor documenta el procedimiento (`tests/gate/w4_calib`) para verificar que las rutas batched, cached y drafted de Nibbler producen los mismos tokens que un forward simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta la puerta de calidad interna del autor, que compara probabilidades de tokens frente al checkpoint sin este fichero:

| Metrica | Resultado |
|---|---|
| dNLL de salida forzada [intervalo 90 %] | +0,0046 [-0,0005, +0,0101] (límite +0,005) |
| dNLL de salida libre (cota 95 %) | -0,0032 (+0,0083) |
| Puerta de salida libre | PASS (0,83 % de pasos seguros perdidos) |
| Velocidad en C# y JavaScript nuevos (frente a fichero con corpus privado) | 9-10 % más lento |
| Velocidad en C++ nuevo y reescrituras | igual |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra aislada; el sistema requiere al menos 32 GiB de memoria de GPU compartida.
- GPU: NVIDIA N1X (compute capability 12.1) sobre Windows 11 en Arm. No hay soporte documentado para A100, H100 ni RTX 4090.
- Memoria del sistema: 128 GB de RAM.
- Controlador: NVIDIA 616.41 o superior.
- Disco: unos 50 GB libres.
- Despliegue: exclusivamente mediante Nibbler (servidor de inferencia del autor). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; la model card solo indica mejoras relativas de velocidad en generación de código nuevo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler | 35B (A3B) | no disponible | NVFP4 en capas densas | Apache 2.0 | Solo Nibbler |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (A3B) | no disponible | NVFP4 solo en expertos MoE | Apache 2.0 | Checkpoint base; requiere Nibbler |
| Qwen4-35B-A3B (original, pesos 16 bits) | 35B (A3B) | no disponible | Sin cuantizar | Apache 2.0 | No referenciado en la informacion disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: no se puede cargar con transformers, llama.cpp ni vLLM. Solo funciona dentro de Nibbler.
- Dependencia estricta del commit `7d83fac3c8f038eebf69d6373e332853fb5001a7` del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4; otro commit puede invalidar la compatibilidad.
- Hardware muy restringido: NVIDIA N1X, Windows 11 en Arm, 128 GB de RAM y 32 GiB de memoria de GPU. Sin soporte para GPU de servidor convencionales.
- Degradación medida en generación de código nuevo en C# y JavaScript de aproximadamente un 9-10 % de velocidad frente a un fichero calibrado con corpus privado.
- El corpus de calibración incluye 772.483 tokens generados por el propio modelo, lo que puede introducir sesgos hacia los estilos de ese texto.
- Riesgo de alucinación: no evaluado en la información disponible; heredado del modelo base.
- Sesgos conocidos: no documentados.
- Uso comercial permitido por Apache 2.0, con atribución a Alibaba Cloud por los pesos originales.
- El fichero requiere verificación SHA-256 por parte del instalador; una copia corrupta o manipulada no se detectaría sin esa comprobación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HelgeKeck/Qwen4-35B-A3B-NVFP4-Nibbler
- Checkpoint base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio de Nibbler: https://github.com/HelgeMagnusKeck/Nibbler
- Releases de Nibbler: https://github.com/HelgeMagnusKeck/Nibbler/releases

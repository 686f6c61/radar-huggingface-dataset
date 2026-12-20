# aag1091/netconfig-slm-qwen3-4b

## Resumen

NetConfig SLM Qwen3-4B es un ajuste fino completo de Qwen/Qwen3-4B-Base (4.022 millones de parámetros) especializado en generar configuraciones de Cisco IOS XE a partir de intenciones expresadas en lenguaje natural. Lo desarrolla el usuario aag1091 como versión v0 de su proyecto NetConfig SLM, construido en público con registro de progreso en slm.aag1091.com.

El modelo resuelve un problema acotado pero recurrente en automatización de redes: traducir una petición en inglés (por ejemplo, crear una VLAN y asignar un puerto en modo access) a sintaxis CLI válida de IOS XE. Al ser un modelo de 4B con licencia Apache-2.0, puede ejecutarse en GPU de consumo mediante GGUF Q4_K_M y desplegarse con llama.cpp u Ollama, lo que reduce el coste frente a modelos generalistas de mayor tamaño.

La relevancia actual radica en su enfoque de validación: las métricas publicadas se obtienen con generaciones sin truncar y una escalera de validación que combina ciscoconfparse2, Batfish (validación semántica) y comprobación de intención, lo que aporta una señal de corrección más estricta que la simple coincidencia textual. El alcance está limitado a seis familias de configuración y exclusivamente a Cisco IOS XE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con max length 1536) |
| Tipos de cuantizacion | GGUF Q4_K_M incluido en el repo; safetensors en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (netconfig-slm-qwen3-4b-q4_k_m.gguf) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-4B-Base denso de 4,02B parámetros, ajustado con fine-tuning de parámetros completos (sin adaptadores) en precisión bf16. El entrenamiento usó una tasa de aprendizaje de 1e-5 con schedule coseno, 2 épocas, batch efectivo de 16 y longitud máxima de 1536 tokens, ejecutado en Hugging Face Jobs sobre A100-large con un coste declarado de 3,19 dólares. La pérdida final de entrenamiento fue 0,0254.

El dataset aag1091/netconfig-slm-dataset v1.0 contiene 5.000 pares intención→configuración repartidos en seis familias: VLAN/L2 switching, trunk ports y SVIs, routing estático, OSPF (área única), BGP (básicos eBGP) e interfaces y gestión. Los splits son 4.496 de entrenamiento, 252 de validación y 252 de test, estratificados con semilla 42. Todas las completions de entrenamiento terminan con la línea `end` de Cisco antes del token EOS. El prompt usa formato ChatML con el turno de sistema/usuario para la intención y el turno de asistente para la configuración; el `generation_config.json` del repo ya incluye los EOS ids [151645, 151643].

## Capacidades

- Generación de configuración CLI de Cisco IOS XE a partir de intenciones en inglés, en seis familias concretas (VLAN/L2, trunk y SVI, routing estático, OSPF, BGP e interfaces/gestión).
- Generación de texto conversacional en formato ChatML.
- Terminación controlada de la configuración con la línea `end` antes del EOS.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Capacidad especial: no dispone de modo thinking ni visión; es un SLM de dominio específico para generación de configuración de red.

## Casos de uso

- Aprovisionamiento de VLAN y puertos access: el modelo recibe una frase como "crear VLAN 100 llamada USERS y asignar GigabitEthernet1/0/1 como access" y devuelve el bloque CLI de IOS XE listo para aplicar; es adecuado porque la familia VLAN/L2 está cubierta con 95,2% de validación Batfish en el test.
- Configuración de trunk ports y SVIs: útil en pipelines que generan configuraciones de agregación de enlaces y gateways inter-VLAN; en el test esta familia alcanzó 100% en Batfish.
- Routing estático entre dispositivos: el modelo traduce la intención de rutas estáticas a comandos `ip route`; la familia obtuvo 97,6% en Batfish.
- Despliegue de OSPF en área única: permite generar bloques de configuración OSPF desde una descripción textual, con 100% de validación Batfish en el test.
- Configuración básica de eBGP: útil para laboratorios y pruebas de conectividad entre sistemas autónomos; la familia BGP alcanzó 100% en Batfish.
- Generación de configuración de interfaces y gestión: cubre hostname, direccionamiento de interfaces y parámetros básicos de administración, con 100% en Batfish.
- Integración en herramientas de automatización de red: al ser un GGUF Q4_K_M ejecutable con llama.cpp u Ollama, puede incrustarse en scripts de provisión que validen la salida con ciscoconfparse2 o Batfish antes de aplicarla en un dispositivo.

## Benchmarks y rendimiento

Evaluación sobre el split de test de 252 filas con generaciones crudas (sin truncar) y decodificación greedy, según la escalera de validación del proyecto:

| Comprobacion | Resultado |
|---|---|
| Parse (ciscoconfparse2) | 100% (252/252) |
| Validacion semantica Batfish | 98,8% (249/252) |
| Intent match (checker crudo) | 86,9% (219/252) |
| Intent match (triaje) | 92,5% (233/252) |
| Clean-stop rate | 94,8% (239/252) |

Desglose por familia en Batfish: BGP 100%, interface y gestión 100%, OSPF 100%, trunk y SVI 100%, routing estático 97,6%, VLAN/L2 95,2%.

Nota del autor: en el triaje, 14 de 26 banderas eran artefactos del checker y 12 eran desajustes reales. Estos resultados superaron el umbral de publicación pre-registrado del proyecto (Batfish ≥ 95% e intent-match ≥ 90%). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con GGUF Q4_K_M; alrededor de 8 GB en bf16 (4,02B parámetros).
- GPU recomendadas: A100-large se usó para el entrenamiento; para inferencia son suficientes GPU de consumo con 4-8 GB de VRAM.
- Cabe en GPU de consumo: sí, con Q4_K_M cabe en tarjetas de 4 GB o superiores (por ejemplo, RTX 3050, RTX 4060, RTX 4090). El notebook de Colab incluido carga el GGUF con offload completo (`n_gpu_layers=-1`).
- Opciones de despliegue: llama.cpp, Ollama y llama-cpp-python; el repo incluye un GGUF Q4_K_M y un notebook de Colab con instrucciones de instalación del build CUDA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NetConfig SLM Qwen3-4B | 4,02B | No disponible | Batfish 98,8%, intent-match 92,5% (triaje) | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-4B-Base | 4,02B | No disponible | No especializado en IOS XE | Apache-2.0 | Hugging Face |
| netconfig-yang-inkling-2-mini | No disponible | No disponible | Adapter para validación de esquema YANG de IOS XE | No disponible | Hugging Face (adapter) |

El modelo base Qwen3-4B-Base es el punto de partida y no está ajustado para generación de configuración de red. El adapter netconfig-yang-inkling-2-mini, del mismo autor, se orienta a razonamiento sobre el esquema YANG nativo de IOS XE y no a la generación directa de CLI, por lo que son complementarios más que equivalentes.

## Limitaciones y advertencias

- Validado únicamente con simulación (Batfish), no sobre hardware físico ni emulador; el alcance v0 no cubre esas comprobaciones.
- Las listas largas de puertos access pueden truncarse en el límite de generación: 12 de las 13 generaciones con parada no limpia fueron truncamientos a mitad de configuración, principalmente en listas de puertos VLAN/L2.
- Se producen errores ocasionales de hostname: 6 de 252 generaciones de test emitieron un hostname incorrecto aunque el resto coincidía con la intención.
- El alcance se limita a las seis familias v0 y exclusivamente a Cisco IOS XE; no cubre otros fabricantes ni áreas de funcionalidad.
- Idioma limitado al inglés: las intenciones deben formularse en inglés.
- Riesgo de alucinación en configuraciones fuera de las seis familias cubiertas; la salida debe validarse con ciscoconfparse2 o Batfish antes de aplicarla en producción.
- Licencia Apache-2.0, compatible con uso comercial; el modelo base Qwen3-4B-Base también es Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/aag1091/netconfig-slm-dataset
- Benchmark: https://huggingface.co/datasets/aag1091/netconfig-stateful-bench
- Adapter YANG (trabajo más reciente): https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Registro del proyecto: https://slm.aag1091.com
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Notebook de demostración en Colab: https://colab.research.google.com/notebook#fileId=https%3A%2F%2Fhuggingface.co%2Faag1091%2Fnetconfig-slm-qwen3-4b%2Fresolve%2Fmain%2Fnetconfig-slm-qwen3-4b.ipynb

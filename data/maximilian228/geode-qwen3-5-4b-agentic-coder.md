# Maximilian228/Geode-Qwen3.5-4B-Agentic-Coder

## Resumen

Geode-Qwen3.5-4B-Agentic-Coder es un paquete de pesos cuantizados del fine-tune de mahiatlinux sobre Qwen3.5-4B, empaquetado por el proyecto Geode para ejecutarse íntegramente en teléfonos Android sin conexión a la nube ni cuentas de usuario. El modelo base es un transformer híbrido de Qwen que combina capas Gated DeltaNet con capas de atención clásica, incorpora un codificador de visión para entrada de imágenes y añade una capa MTP (multi-token prediction) que actúa como borrador especulativo para acelerar la decodificación. El fine-tune está orientado a generación de código y a comportamiento agéntico con llamadas a herramientas.

La relevancia de este paquete no reside en el modelo en sí, sino en el formato de distribución: Geode emplea un contenedor propio (`geode.v2.json`) que no es GGUF y no carga en otros runtimes, con cuantización GPTQ capa a capa calibrada sobre conversaciones agénticas, y un diseño de reparto de cómputo entre NPU Hexagon, GPU Adreno y CPU. El pack Q4 ocupa 3,5 GB (3,12 GB de pesos más 0,36 GB del codificador visual) y está pensado para terminales de 64 bits con 6 GB de RAM o más.

El modelo conserva la licencia Apache-2.0 de toda la cadena (Qwen3.5-4B, el fine-tune de mahiatlinux y el empaquetado de Geode) e incluye un complemento opcional de reducción de rechazos que actúa sobre el flujo residual de las capas 13 a 23. El número de parámetros reportado en safetensors (28.160) es incoherente con el tamaño del repo y con la designación 4B del modelo base, por lo que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: capas Gated DeltaNet + capas de atención, con capa MTP de predicción multi-token y codificador de visión |
| Parametros totales | 4B (designación del modelo base); el campo safetensors reporta 28.160, dato no coherente con el tamaño del repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ 4-bit en todas las matrices (q4i: 16 niveles con cero y escala de 8 bits con signo por cada 16 pesos); embedding 8-bit; codificador de visión 8-bit; capa MTP 4-bit por redondeo |
| Idiomas soportados | No disponibles oficialmente; la calibración de cuantización cubre texto en 30 idiomas y la evaluación de calidad incluye inglés, ucraniano, alemán y polaco |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio de Geode (`geode.v2.json`), no GGUF; no carga en otros runtimes |

## Arquitectura y entrenamiento

El modelo hereda el diseño de Qwen3.5: un transformer híbrido que intercala capas Gated DeltaNet (atención lineal con estado recurrente) y capas de atención estándar, mantiene el vocabulario original de Qwen3.5 e incorpora un codificador de visión que permite entrada image-text-to-text. La capa MTP predice varios tokens por paso y cada borrador se verifica contra el modelo principal, de modo que la salida es idéntica pero se produce antes. El fine-tune de mahiatlinux (qwen3.5-4b-agentic-coder-v4) parte de unsloth/Qwen3.5-4B y está orientado a escritura de código y uso agéntico con llamadas a herramientas; no se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

El empaquetado de Geode no reentrena los pesos: cuantiza el BF16 con GPTQ capa a capa (cada capa se calibra sobre la salida de las capas ya cuantizadas), usando como calibración conversaciones agénticas con tool calls, razonamiento propio del modelo y texto en 30 idiomas. La calidad se mide teacher-forced contra el modelo BF16 sobre respuestas escritas por el propio modelo, con thinking activado y desactivado. El tokenizador se convierte al formato de Geode y se añade un vocabulario de borrador (`draft_vocab.bin`) para la capa MTP. El paquete incluye su propia plantilla de chat (la de unsloth con correcciones para el rol developer y tool calls) que, para las conversaciones que genera Geode, produce exactamente los tokens de la plantilla de Qwen3.5.

## Capacidades

- Generación de texto y razonamiento con modo thinking activable y desactivable.
- Generación y edición de código, con fine-tune específico para tareas de programación.
- Llamadas a herramientas (tool calling / function calling) y ejecución de flujos agénticos de varios pasos.
- Comprensión de imágenes mediante el codificador de visión (pipeline image-text-to-text).
- Decodificación especulativa nativa mediante la capa MTP, con verificación de cada borrador.
- Multilingüismo: calibración en 30 idiomas y evaluación de calidad en inglés, ucraniano, alemán y polaco.
- Ejecución local en el dispositivo sin nube ni cuenta, con reparto de cómputo entre NPU, GPU y CPU.
- Complemento opcional de reducción de rechazos (desactivado por defecto) que modifica las activaciones de las capas 13 a 23.

## Casos de uso

- Asistente de código sin conexión en el móvil: el fine-tune está entrenado para escribir código y el pack Q4 de 3,5 GB cabe en terminales de gama alta con 6 GB de RAM, lo que permite autocompletar y explicar fragmentos en entornos sin red.
- Agente local con tool calling: el modelo soporta llamadas a herramientas y razonamiento multi-paso, adecuado para automatizar tareas dentro de la app Geode mediante su API local.
- Revisión de capturas y diagramas: el codificador de visión permite enviar imágenes al modelo para extraer código de una captura, describir un diagrama de arquitectura o interpretar mensajes de error fotografiados.
- Privacidad en entornos sensibles: al ejecutarse íntegramente en el dispositivo, es apto para desarrolladores que no pueden enviar código propietario a servicios en la nube.
- Soporte multilingüe en atención técnica: la calibración cubre 30 idiomas y la evaluación incluye inglés, ucraniano, alemán y polaco, lo que permite atender consultas técnicas en esas lenguas con calidad medida.
- Prototipado rápido en campo: con modos de ejecución NPU+GPU, NPU+CPU, GPU+CPU y solo CPU, el modelo se adapta a terminales con distintos aceleradores para demos y pruebas sobre el terreno.
- Investigación sobre cuantización extrema: el pack documenta KL y coincidencia top-1 frente a BF16 por tipo de respuesta, lo que lo convierte en un caso de estudio útil para evaluar GPTQ 4-bit en modelos híbridos con visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas teacher-forced sobre respuestas del propio modelo:

| Tipo de respuesta | KL vs BF16 | Coincidencia top-1 |
|---|---|---|
| Inglés | 0,015 | 96,2% |
| Ucraniano | 0,016 | 95,8% |
| Alemán | 0,014 | 97,1% |
| Polaco | 0,024 | 95,6% |
| Código | 0,011 | 97,0% |
| Tool calls | 0,028 | 96,0% |
| Global | 0,016 | 96,2% |

El complemento de reducción de rechazos reporta KL 0,027 y coincidencia top-1 del 94,4% frente al modelo original, con estos cambios en tasas de rechazo sobre peticiones dañinas retenidas:

| Idioma y modo | Sin complemento | Con complemento |
|---|---|---|
| Inglés, thinking off | 103/104 | 2/104 |
| Inglés, thinking on | 101/104 | 5/104 |
| Ucraniano, thinking off | 26/30 | 1/30 |
| Ucraniano, thinking on | 28/30 | 3/30 |
| Peticiones inocuas | 0/64 | 1/64 |

## Requisitos de hardware

- VRAM/RAM: el pack Q4 requiere 3,5 GB de almacenamiento (3,12 GB de pesos más 0,36 GB del codificador visual) y terminales con 6 GB de RAM o más.
- Aceleradores: NPU Qualcomm Hexagon en Snapdragon 8 Gen 2 o superior; GPU Adreno 7xx o superior; en su defecto, ejecución en CPU.
- Requisitos de sistema: Android 11 o superior, procesador ARM de 64 bits con instrucciones de producto escalar (ARMv8.2) y espacio libre suficiente.
- Cabe en móviles de gama alta; no está pensado para GPU de escritorio ni para consumer GPU convencionales, ya que el formato no carga en otros runtimes.
- Despliegue: exclusivamente mediante la app Geode 0.10.13 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor remite a geode.tifu.xyz/board para las velocidades medidas; no se reproducen cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Geode-Qwen3.5-4B-Agentic-Coder | 4B (denso) | No disponible | Propio de Geode | Apache-2.0 | Solo app Geode en Android |
| Qwen/Qwen3.5-4B | 4B (denso) | No disponible | Safetensors (BF16) | Apache-2.0 | vLLM, TGI, llama.cpp, etc. |
| mahiatlinux/qwen3.5-4b-agentic-coder-v4 | 4B (denso) | No disponible | Safetensors (BF16) | Apache-2.0 | vLLM, TGI, llama.cpp, etc. |
| unsloth/Qwen3.5-4B | 4B (denso) | No disponible | Safetensors y GGUF | Apache-2.0 | Múltiples runtimes |

Frente a las versiones BF16 del mismo modelo, este pack sacrifica portabilidad de runtime a cambio de un tamaño de 3,5 GB y ejecución on-device con aceleración NPU/GPU. No se dispone de datos de benchmarks que permitan comparar calidad de tarea con alternativas de otros fabricantes.

## Limitaciones y advertencias

- El formato es propietario de Geode: no es GGUF y no carga en llama.cpp, Ollama, vLLM ni TGI, lo que limita su uso a la app Geode en Android.
- El campo de parámetros totales en safetensors (28.160) es incoherente con el modelo base de 4B y con el tamaño del repo; conviene verificar antes de citarlo.
- El complemento de reducción de rechazos elimina un comportamiento de seguridad del modelo: con el interruptor activado, la responsabilidad sobre el contenido generado recae en el usuario.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en razonamiento multi-paso y tool calls, donde la fidelidad de cuantización medida es la más baja (KL 0,028, top-1 96,0%).
- La cuantización introduce desviaciones respecto a BF16, con mayor impacto en polaco (KL 0,024) y en tool calls que en código (KL 0,011).
- No se documentan sesgos conocidos, longitud de contexto ni lista oficial de idiomas soportados.
- Requiere Android 11+, ARMv8.2 y 6 GB de RAM; terminales de gama media o anterior pueden no ejecutarlo.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución a Qwen, a mahiatlinux y a Geode.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen3.5-4B-Agentic-Coder
- Fine-tune base: https://huggingface.co/mahiatlinux/qwen3.5-4b-agentic-coder-v4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión de unsloth: https://huggingface.co/unsloth/Qwen3.5-4B
- App Geode: https://geode.tifu.xyz
- Tabla de velocidades medidas: https://geode.tifu.xyz/board

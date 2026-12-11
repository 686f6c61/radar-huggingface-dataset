# eschatialabs/Deixis-0.8B

## Resumen

Deixis-0.8B es un modelo de visión-lenguaje de pequeno tamano (852.985.920 parámetros) desarrollado por Eschatia Labs (Mert Kaya, con Berk Demirci de TED University) para una tarea muy concreta: el *grounding* de pantalla. Dada una captura de pantalla y una instrucción en inglés, turco, alemán, japonés, coreano o chino, el modelo devuelve un objeto JSON con un punto de clic, una caja delimitadora, un arrastre o una negativa explícita cuando el objetivo no está en pantalla.

El modelo parte de Hcompany/Holo-3.1-0.8B y se ajusta con la arquitectura Qwen3.5 (`Qwen3_5ForConditionalGeneration`). Su relevancia radica en que resuelve el problema del *computer use* a escala de dispositivo: es lo bastante pequeno para ejecutarse en una GPU de consumo e incluso en el navegador, y ofrece una receta completa (pesos, código y dataset) bajo Apache-2.0, algo poco habitual en el espacio de los agentes de interfaz.

Frente a su modelo base, las mejoras son sustanciales: la precisión de clic sube del 30,6% al 44,5%, el IoU50 de caja del 1,3% al 29,8%, la precisión de arrastre del 9,0% al 31,7% y la negativa ante objetivos ausentes del 20,8% al 63,3%, reduciendo además las falsas negativas del 24,9% al 5,5%. Es la variante pequena de la familia Deixis, que también incluye Deixis-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer, Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 hasta IQ4_XS (repositorio Deixis-0.8B-GGUF) |
| Idiomas soportados | en, tr, de, ja, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF disponible por separado |

## Arquitectura y entrenamiento

Deixis-0.8B es un modelo vision-lenguaje basado en la arquitectura Qwen3.5, implementado como `Qwen3_5ForConditionalGeneration`. Se obtiene por ajuste fino del modelo Hcompany/Holo-3.1-0.8B. El modelo produce respuestas en forma de un único objeto JSON sobre una rejilla normalizada de 0 a 1.000 sobre la captura de pantalla, de modo que las coordenadas se convierten a píxeles multiplicando x por ancho/1000 e y por alto/1000.

El ajuste se orientó a cuatro formas de respuesta (clic, caja, arrastre y negativa) y a seis idiomas. Las pantallas de entrenamiento son únicamente en inglés, turco y alemán, por lo que las mejoras observadas en japonés, coreano y chino son transferencia entre idiomas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó con `vllm` 0.34.0 y `transformers` 5.22.2.

## Capacidades

- *Grounding* de pantalla: localización de elementos de interfaz en capturas mediante punto de clic, caja delimitadora o arrastre.
- Negativa explícita: devuelve `{"not_found": true}` cuando el objetivo no está presente en la pantalla.
- Salida estructurada: todas las respuestas son un objeto JSON sobre una rejilla de 0 a 1.000.
- Multilingüe: instrucciones en inglés, turco, alemán, japonés, coreano y chino simplificado.
- Comprensión de imágenes (image-text-to-text) orientada a interfaces de usuario.
- Capacidad de razonamiento multi-paso encadenando varias llamadas de grounding para tareas de agente.
- No se documenta soporte de *tool calling* genérico ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Automatización de escritorio (RPA): el modelo localiza botones y campos en capturas para que un orquestador ejecute clics y arrastres, sustituyendo selectores frágiles por *grounding* visual.
- Agentes de navegador: dado un objetivo en lenguaje natural, devuelve las coordenadas del elemento en la página para que el agente web actúe sobre ella.
- Pruebas de interfaz (UI testing): generación de acciones de clic y arrastre sobre pantallas para validar flujos de forma automática en pipelines de CI.
- Accesibilidad: interpretación de capturas para asistir a usuarios con dificultades motoras, traduciendo instrucciones verbales en coordenadas de acción.
- Asistencia en el dispositivo: al caber en una GPU de consumo y ejecutarse en el navegador, permite automatización local sin enviar capturas a la nube, útil en entornos con privacidad estricta.
- Entornos aislados (air-gapped): despliegue en máquinas con memoria ajustada para automatizar aplicaciones internas sin conexión.
- Soporte multilingüe de escritorio: automatización de aplicaciones en japonés, coreano o chino aunque el entrenamiento de pantallas fuera en inglés, turco y alemán.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre DeixisBench test v2 (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Click accuracy (refusal prompt) | 44,5% |
| Box IoU50 | 29,8% |
| Drag accuracy | 31,7% |
| Absent targets refused | 63,3% |
| Present targets refused (menor es mejor) | 5,5% |

Comparación con el modelo base Holo-3.1-0.8B según la model card: clic 30,6% → 44,5%; IoU50 1,3% → 29,8%; arrastre 9,0% → 31,7%; negativa de ausentes 20,8% → 63,3%; falsas negativas 24,9% → 5,5%. La precisión de clic mejora en los seis idiomas, entre 9,0 puntos (chino) y 21,2 puntos (turco).

## Requisitos de hardware

- VRAM estimada: con 852.985.920 parámetros, en FP16 requiere aproximadamente 1,7 GB de pesos; en cuantización Q8_0 en torno a 0,9 GB y en IQ4_XS alrededor de 0,5 GB, más el coste del codificador visual y del contexto.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060/4060 o superiores) es suficiente; también A100/H100 para despliegues de alto rendimiento.
- Cabe en GPU de consumo: sí, y está disenado para ejecutarse en el navegador y en dispositivos de borde.
- Opciones de despliegue: `transformers`, `vllm` (evaluado con la versión 0.34.0), `llama.cpp` mediante el repositorio GGUF (Q8_0 a IQ4_XS), y potencialmente Ollama a partir de los GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding / negativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deixis-0.8B | 852.985.920 | no disponible | 44,5% clic; 63,3% negativa ausentes; 5,5% falsas negativas | Apache-2.0 | Hugging Face, GGUF |
| Deixis-4B | no disponible | no disponible | 46,2% IoU50; 37,0% arrastre; 70,6% negativa; 4,3% falsas negativas | Apache-2.0 | Hugging Face |
| Qwen3-VL-4B | no disponible | no disponible | 73,9% negativa con 34,2% falsas negativas | no disponible | no disponible |
| UI-Venus-1.5 | no disponible | no disponible | clic más preciso que Deixis según la model card | no disponible | no disponible |

Los datos de Deixis-4B, Qwen3-VL-4B y UI-Venus-1.5 provienen de la comparación incluida en la model card del autor; el resto de especificaciones no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El entrenamiento de pantallas solo cubre inglés, turco y alemán; el rendimiento en japonés, coreano y chino depende de transferencia y puede ser menos fiable.
- La precisión de caja (29,8% IoU50) y de arrastre (31,7%) es moderada; para tareas que exijan localización precisa conviene valorar la variante Deixis-4B.
- Riesgo de alucinación de coordenadas: el modelo puede devolver un punto o caja plausible para un objetivo inexistente si la negativa falla (5,5% de falsas negativas en objetivos presentes y 36,7% de ausentes no rechazados).
- No se documentan sesgos específicos ni la composición del dataset de entrenamiento, lo que limita la auditoría.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Holo-3.1-0.8B.
- No se dispone de información sobre longitud de contexto, lo que condiciona el encadenamiento de muchas capturas o instrucciones largas.
- Orientado exclusivamente a *grounding* de pantalla; no es un modelo conversacional general ni sustituye a un LLM de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Deixis-0.8B
- Variante GGUF: https://huggingface.co/eschatialabs/Deixis-0.8B-GGUF
- Modelo hermano Deixis-4B: https://huggingface.co/eschatialabs/Deixis-4B
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-0.8B
- Dataset DeixisBench: https://huggingface.co/datasets/eschatialabs/DeixisBench
- Sitio web: https://deixisai.com
- Demo: https://demo.deixisai.com
- Paper (submission ICAIIC 2027): https://deixisai.com/research
- GitHub: https://github.com/EschatiaLabs/Deixis
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

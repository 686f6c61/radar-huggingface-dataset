# agentic-underground/qwen3-0.6b-to-1.7b-bridge

## Resumen

Qwen3-0.6B → Qwen3-1.7B bridge es un artefacto de investigación publicado por agentic-underground que implementa el método LatentPort de Simon Villani (arXiv:2609.25053) sobre la familia Qwen3. No es un modelo de lenguaje autónomo, sino un puente KV (*key/value bridge*) de 239 MB que traduce el estado interno residual de Qwen3-0.6B a la memoria de claves y valores que Qwen3-1.7B habría construido al leer el mismo prompt. El modelo grande responde a partir de esa memoria traducida sin leer el prompt directamente.

La relevancia técnica reside en la decodificación especulativa a nivel de estado oculto: al evitar que el modelo de 1.7B procese el prompt completo, se reduce el tiempo hasta el primer token. En la medición reportada sobre una RTX 3090 con prompts sintéticos de unos 256 tokens, el 1.7B puenteado responde 1,47× antes que el 1.7B leyendo el prompt, frente a un techo teórico de 2,03× en esa misma ejecución. La ganancia crece con la longitud del prompt.

El puente se apoya en que ambos modelos comparten geometría de atención (28 capas, 8 cabezas KV de 128 dimensiones), condición que el paper asume. El repositorio contiene únicamente los tensores del puente, no los pesos de ninguno de los dos modelos Qwen3, que deben descargarse por separado. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | puente KV sobre transformer denso (Qwen3); no es un modelo generativo |
| Parametros totales | no disponible (artefacto de 239 MB; los modelos base tienen 0,6B y 1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por el contexto de Qwen3-1.7B, no especificado en la informacion) |
| Tipos de cuantizacion | tensores en f16 (`k.<l>`, `v.<l>`) y f32 (`ck.<l>`, `cv.<l>`); no se documentan cuantizaciones adicionales |
| Idiomas soportados | no disponible (heredados de Qwen3, no declarados en el repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (239 MB, sin bloque `__metadata__`) |

## Arquitectura y entrenamiento

El puente se compone de cuatro familias de tensores por capa destino: `k.<l>` y `v.<l>` en f16 con forma `2049 × 1024`, que mapean el flujo residual del 0.6B a las claves y valores del 1.7B; `ck.<l>` y `cv.<l>` en f32 con forma `128 × 128`, que contienen la corrección aprendida plegada a una matriz por anchura de cabeza; además de `layer_of`, que indica qué capa del 0.6B alimenta cada capa del 1.7B, y `meta`, con las constantes de forma que necesita el lector. Ambos modelos base tienen 28 capas y 8 cabezas KV de 128 dimensiones, geometría emparejada que el método exige.

El ajuste sigue el método de LatentPort (arXiv:2609.25053v1) con herramientas propias de agentic-underground no publicadas. Los prompts usan la plantilla de chat de Qwen3 con el modo de razonamiento desactivado. La corrección aprendida aporta una mejora medible: sobre preguntas no vistas durante el ajuste, los mapas solos alcanzan un NCR (native-closure ratio, Eq. 8 del paper) de 0,645, mientras que con la corrección suben a 0,805. El control con un donante incorrecto (la memoria de otra pregunta) da −0,374 y −0,127 respectivamente, lo que confirma que el puente transporta información específica del prompt y no una señal genérica.

## Capacidades

- Traducción de estado oculto: convierte el flujo residual de Qwen3-0.6B en claves y valores compatibles con Qwen3-1.7B.
- Inferencia acelerada: reduce el tiempo hasta el primer token del 1.7B al evitar que procese el prompt completo (1,47× en prompts de ~256 tokens).
- Escalado con la longitud: la ganancia aumenta con prompts más largos, según la reproducción del paper en el par 4B → 27B (1,36× a 128 tokens, 3,39× a ~16K).
- Lectura de prompts vía donante: el modelo pequeño actúa como lector y el grande como respondedor.
- Integración en Rust mediante `prattle_core::bridge` del repositorio prattle_not.
- No soporta tool calling, agentes, visión ni audio por sí mismo; esas capacidades dependerían del Qwen3-1.7B subyacente y no están documentadas para el puente.

## Casos de uso

- Investigación en eficiencia de inferencia: reproducir el experimento de LatentPort sobre una segunda familia de modelos para validar la generalización del método más allá del par original 4B → 27B.
- Reducción de latencia en primera respuesta: en servicios donde el tiempo hasta el primer token es crítico, puentear el 1.7B con el 0.6B como lector puede recortar aproximadamente un tercio del tiempo en prompts cortos y más en prompts largos.
- Servicio de chat con prompts largos: al crecer la ventaja con la longitud del contexto, resulta adecuado para escenarios de documentación extensa donde el prompt supera varios miles de tokens.
- Banco de pruebas de seguridad de puentes: el propio autor documenta que las instrucciones de sistema no se transportan de forma fiable, lo que convierte este artefacto en un caso de estudio para diseñar guardarraíles externos al modelo.
- Docencia y divulgación: ejemplo concreto y reproducible de decodificación especulativa a nivel de estado oculto, con código en Rust y métricas publicadas.
- Evaluación comparativa de arquitecturas emparejadas: útil para estudiar qué condiciones de geometría (capas, cabezas KV) hacen viable un puente entre dos modelos de la misma familia.

## Benchmarks y rendimiento

| Metrica | Mapas solos | Mapas + correccion aprendida | Control (donante incorrecto) |
|---|---|---|---|
| NCR en preguntas no vistas | 0,645 | 0,805 | −0,374 / −0,127 |
| Respuestas correctas de 7 | 7 | 7 | no disponible |

| Metrica de latencia | Valor |
|---|---|
| Tiempo hasta primer token, 1.7B puenteado vs 1.7B leyendo el prompt | 1,47× (IC 95%: 1,46–1,48) más rápido |
| Techo en la misma ejecución (1.7B solo ÷ 0.6B solo) | 2,03× |
| Referencia del paper en el par 4B → 27B | 1,36× a 128 tokens; 3,39× a ~16K tokens |

Medición realizada en una RTX 3090 con ambos modelos en la misma tarjeta, prompts sintéticos de ~256 tokens, 8 prompts × 3 repeticiones en orden rotado, un token de puente y verificación de contadores en cada ejecución. El NCR es una ratio de pérdida, no una tasa de coincidencia de tokens.

## Requisitos de hardware

- VRAM estimada: el puente ocupa 239 MB; hay que sumar la memoria de Qwen3-0.6B (unos 1,2 GB en f16) y Qwen3-1.7B (unos 3,4 GB en f16), más la caché KV.
- GPU recomendadas: RTX 3090 (configuración medida por el autor), A100, H100 para producción; cualquier GPU con al menos ~8 GB permite alojar ambos modelos en f16.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más en f16; con cuantización de los modelos base, en 6 GB o menos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa; se lee mediante `prattle_core::bridge` del repositorio prattle_not en Rust.
- Latencia: 1,47× más rápido en tiempo hasta el primer token que el 1.7B sin puente en prompts de ~256 tokens; throughput no documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B → 1.7B bridge | puente KV | 239 MB de artefacto | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| SmolLM2-135M → 360M bridge | puente KV | no disponible | no disponible | Apache-2.0 (según repo) | Hugging Face, ejecutable en navegador |
| Qwen3-1.7B (sin puente) | LLM denso | 1,7B | no disponible en la informacion | Apache-2.0 | Hugging Face |

No se dispone de benchmarks comparativos entre el puente Qwen3 y el puente SmolLM2 en la información proporcionada; el autor indica que el de SmolLM2 es el primer puente de la reproducción y que corre en el navegador, mientras que el de Qwen3 corre en servidor.

## Limitaciones y advertencias

- Seguridad: el modelo respondedor no lee el prompt ni el system prompt, y el puente no transporta sus instrucciones de forma fiable. En seis pares medidos, una regla fijada en el system prompt se incumple más a menudo con puente que sin él. No deben usarse instrucciones de sistema como guardarraíles.
- No es un modelo autónomo: requiere Qwen3-0.6B y Qwen3-1.7B descargados por separado, y no funciona con `transformers` estándar.
- Solo apto para geometrías emparejadas: exige 28 capas y 8 cabezas KV de 128 dimensiones en ambos modelos.
- Riesgo de alucinación: no evaluado de forma específica en la información disponible; el NCR mide pérdida, no veracidad.
- Idiomas: no declarados en el repositorio; dependen de Qwen3 y no están verificados para el puente.
- Licencia: Apache-2.0 permite uso comercial, pero el método subyacente (LatentPort) también es Apache-2.0 y requiere atribución.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación, no un componente listo para producción.
- Herramientas de ajuste no publicadas, lo que limita la reproducibilidad completa del proceso de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/agentic-underground/qwen3-0.6b-to-1.7b-bridge
- Paper LatentPort: https://huggingface.co/papers/2609.25053 (arXiv:2609.25053)
- LatentPort: https://latentport.com/
- Repositorio LatentPort: https://github.com/LatentPort/latentport
- Reproducción prattle_not: https://github.com/agentic-underground/prattle_not
- Guía de reproducción: https://github.com/agentic-underground/prattle_not/blob/main/documents/REPRODUCTION.md
- Puente previo SmolLM2: https://huggingface.co/agentic-underground/smollm2-135m-to-360m-bridge
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B

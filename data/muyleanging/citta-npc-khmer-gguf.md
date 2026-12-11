# muyleanging/Citta-NPC-Khmer-GGUF

## Resumen

Citta-NPC-Khmer-GGUF es la cuantización Q4_K_M en formato GGUF del modelo Citta-NPC-Khmer, desarrollado por el usuario muyleanging. Se trata de un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,54 mil millones) especializado en la generación de diálogos para personajes no jugables (NPC) en videojuegos de rol, con soporte nativo del idioma jemer (khmer) y del inglés. Su propósito es ejecutarse en dispositivos móviles y de escritorio dentro de motores de juego como Unity, Godot o Flutter, así como en entornos de inferencia local como llama.cpp, Ollama y LM Studio.

El modelo resuelve el problema de dotar a los NPC de diálogos dinámicos y estructurados en jemer, devolviendo respuestas en formato JSON con campos como `reply`, `emotion`, `action` y `target`, lo que facilita su integración en lógica de juego. Está pensado para inferencia on-device, con un tamaño de repositorio de 1,0 GB, lo que lo hace viable en hardware de consumo.

La relevancia actual radica en la escasez de modelos abiertos que cubran el jemer con calidad suficiente para producción y en la creciente demanda de IA generativa local en videojuegos. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que amplía su aplicabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin detalle en la model card) |
| Parametros totales | 1.543.714.304 (~1,54 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base dispone de una variante MLX 4-bit |
| Idiomas soportados | jemer (km), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `citta-npc-khmer-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Citta-NPC-Khmer más allá de indicar que es un modelo de generación de texto fusionado ("full fused model"). No se especifica si emplea atención estándar, atención lineal u otras variantes, ni el número de capas, cabezas de atención o dimensión oculta. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable es su especialización en un formato de salida JSON estructurado con campos predefinidos (`reply`, `emotion`, `action`, `target`) y su enfoque en el jemer para NPC de RPG. El prompt de ejemplo de la model card muestra un sistema de instrucciones que define el personaje, el nivel de lenguaje, la ubicación, los rasgos de personalidad, el estado del juego (HP, quest, items, clue), las acciones disponibles y las emociones disponibles, lo que sugiere un ajuste fino orientado a seguir este esquema de manera consistente.

## Capacidades

- Generación de texto conversacional en jemer e inglés orientada a diálogos de NPC.
- Salida estructurada en JSON con campos `reply`, `emotion`, `action` y `target`.
- Soporte de acciones de juego predefinidas: `none`, `offer_quest`, `complete_quest`, `open_shop`, `give_item`, `give_clue`, `heal_player`, `attack`, `flee`, `follow_player`, `end_dialogue`.
- Soporte de emociones predefinidas: `neutral`, `happy`, `curious`, `angry`, `sad`, `fearful`, `proud`, `mysterious`.
- Capacidad de mantener contexto de estado de juego (HP, quest, items, clue) dentro del prompt de sistema.
- Respuestas breves (1-2 frases) adecuadas para síntesis de voz.
- Inferencia on-device en Android, iOS, Windows, macOS, Unity, Godot, Flutter, Ollama y LM Studio.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling genérico, agentes multi-paso, visión ni audio.

## Casos de uso

- Diálogos de NPC en RPG móviles: el modelo genera respuestas en jemer con emoción y acción asociadas, integrándose en Unity mediante LLMUnity o en Godot mediante godot-llama-cpp para poblar aldeas y misiones con personajes conversacionales.
- Sistemas de misiones dinámicas: a partir del estado `quest` en el prompt, el modelo puede devolver `action: offer_quest` o `complete_quest`, permitiendo que la lógica de juego avance sin guiones predefinidos.
- Comercio y economía interna: el modelo puede emitir `action: open_shop` o `give_item`, habilitando tiendas gestionadas por NPC que reaccionan al contexto del jugador.
- Guía y pistas dentro del juego: con el campo `clue` en el estado, el NPC puede devolver `give_clue` para orientar al jugador hacia templos o ubicaciones, útil en juegos de exploración.
- Combate y huida: las acciones `attack` y `flee` permiten que NPC hostiles o cobardes respondan de forma coherente a la situación del jugador.
- Localización de contenido para el mercado camboyano: estudios que quieran lanzar RPG en jemer pueden usar el modelo para generar diálogos nativos sin depender de traductores, con salida JSON lista para parsear.
- Prototipado rápido en Flutter o LM Studio: desarrolladores pueden probar el modelo en escritorio antes de desplegarlo en móvil, gracias al mismo archivo GGUF.
- Síntesis de voz para NPC: las respuestas cortas (1-2 frases) están pensadas para ser leídas por TTS, facilitando la integración con pipelines de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización Q4_K_M y ~1,54 mil millones de parámetros, el archivo pesa aproximadamente 1,0 GB; se estima un uso de VRAM/RAM en torno a 1,5-2,5 GB incluyendo overhead de contexto y KV cache (estimación, no confirmada por el autor).
- GPU recomendadas: no disponible en la model card; por tamaño, cualquier GPU con al menos 2-4 GB de memoria libre debería poder ejecutarlo.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores, así como en Apple Silicon y GPUs integradas recientes.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio, LLMUnity, godot-llama-cpp, Flutter (vía bindings de llama.cpp).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de NPC en jemer en la documentación proporcionada. Como referencia general de la misma categoría (modelos pequeños ~1-2B para on-device), podrían considerarse alternativas como Qwen2.5-1.5B-Instruct o Gemma-2-2B, pero no se han proporcionado datos comparativos de rendimiento, contexto ni licencia en la información disponible, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Citta-NPC-Khmer-GGUF | ~1,54B | no disponible | Apache 2.0 | NPC RPG en jemer, salida JSON |
| Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en esta ficha | Apache 2.0 | Propósito general |
| Gemma-2-2B | ~2B | no disponible en esta ficha | Gemma license | Propósito general |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado para NPC de temática camboyana, puede reflejar estereotipos culturales o de género en los personajes generados.
- Riesgo de alucinación: como todo modelo de 1,5B, puede inventar detalles de la trama, objetos o ubicaciones no presentes en el estado del juego; se recomienda validar el JSON de salida contra el esquema y el estado real antes de aplicarlo.
- Limitaciones de contexto o idioma: solo se declaran jemer e inglés; el rendimiento fuera de estos idiomas no está garantizado. La longitud de contexto no está documentada, lo que dificulta planificar conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se han documentado restricciones adicionales.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validación comunitaria; el autor no publica benchmarks ni detalles de entrenamiento, lo que limita la evaluación de calidad. El formato de salida JSON depende de que el prompt de sistema incluya el esquema exacto; cambios en el esquema pueden degradar el cumplimiento.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo base; para máxima calidad en escritorio podría considerarse el modelo fusionado original o la variante MLX 4-bit en Apple Silicon.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/muyleanging/Citta-NPC-Khmer-GGUF
- Modelo base: https://huggingface.co/muyleanging/Citta-NPC-Khmer
- Variante Apple Silicon MLX 4-bit: https://huggingface.co/muyleanging/Citta-NPC-Khmer-4bit
- GitHub (código y Playtest Studio): https://github.com/MuyleangIng/Citta-NPC-Khmer

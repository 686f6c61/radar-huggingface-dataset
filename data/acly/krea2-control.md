# Acly/Krea2-Control

## Resumen

Krea2-Control es un LoRA de control para el modelo de generacion de imagenes Krea 2, concretamente sobre el checkpoint base krea/Krea-2-Raw. Lo publica el usuario Acly como una conversion no oficial del LoRA `krea2-anythng` creado por tori29umai. Su funcion es guiar la generacion de Krea 2 a partir de la silueta y la composicion general de una imagen de entrada, de modo que el modelo respete la estructura del control y rellene el resto con el estilo y el prompt indicados.

Se trata de un adaptador de bajo rango (LoRA) y no de un modelo completo: pesa aproximadamente 0,4 GB y se aplica sobre Krea 2 en tiempo de inferencia. El autor ha convertido los pesos originales de FP32 a FP16 en formato safetensors, reduciendo a la mitad el tamano del fichero con una diferencia visual media de 1,68 sobre 255 en una prueba de lineas de control.

Es relevante para quien ya trabaje con Krea 2 y necesite un control estructural ligero sin recurrir a un ControlNet completo. La licencia es la Krea 2 Community License, con una politica de uso aceptable asociada, y se trata de una conversion no respaldada por Krea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea 2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagenes) |
| Tipos de cuantizacion | FP16 (pesos convertidos desde FP32); no se documentan otras |
| Idiomas soportados | no disponible (los prompts dependen del modelo base) |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El fichero es un adaptador LoRA pensado para inyectarse en el modelo de difusion Krea 2 (base krea/Krea-2-Raw). El LoRA original, `krea2-anythng_step_007000.safetensors`, fue entrenado por tori29umai para condicionar la generacion a partir de la silueta y la composicion amplia de una imagen de control. No se dispone de informacion sobre el dataset de entrenamiento, el numero de pasos mas alla del indicado en el nombre del checkpoint (7000) ni sobre la estrategia de condicionamiento interna.

La unica modificacion tecnica documentada por Acly es la conversion de precision: los pesos pasan de FP32 a FP16 en safetensors, lo que reduce el tamano del repositorio a la mitad. En una prueba con lineas de control, la diferencia media de salida fue de 1,68/255, considerada poco apreciable visualmente. No se documentan otras innovaciones (decodificacion especulativa, atencion lineal, etc.), ya que se trata de un adaptador y no de un modelo autonomo.

## Capacidades

- Control de composicion: guia la generacion de Krea 2 siguiendo la silueta y la estructura general de una imagen de entrada.
- Generacion de imagenes condicionada: se combina con el prompt de texto del modelo base para producir imagenes que respetan el layout del control.
- Transferencia de layout: permite reutilizar la composicion de una referencia mientras se cambia el contenido o el estilo mediante el prompt.
- Compatibilidad con el ecosistema Krea 2: al ser un LoRA sobre krea/Krea-2-Raw, hereda las capacidades del modelo base.
- Formato ligero: el adaptador en FP16 facilita su carga junto al modelo base en flujos de difusion habituales.
- No se documentan capacidades de tool calling, agentes, vision o audio, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Control de composicion en ilustracion: se introduce un boceto o una imagen de referencia y se genera una ilustracion final que respeta la silueta, cambiando el estilo mediante el prompt.
- Reutilizacion de layouts en diseno grafico: a partir de una plantilla con la distribucion de elementos, se generan variantes con distinto contenido manteniendo la estructura.
- Prototipado rapido de escenas: se parte de una composicion aproximada (bloques, siluetas) y se obtiene una imagen detallada para iterar sobre ideas.
- Coherencia de encuadre en series de imagenes: se fija una composicion comun y se generan varias imagenes con el mismo layout para mantener consistencia visual.
- Guiado por silueta en concept art: se usa la silueta de un personaje u objeto como control para explorar variaciones de material, iluminacion o estilo.
- Integracion en pipelines de difusion existentes: al ser un LoRA en safetensors, se carga junto a Krea 2 en flujos de generacion ya montados para anadir control estructural sin cambiar de modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la diferencia media de salida de 1,68/255 en la prueba de lineas de control tras la conversion de FP32 a FP16.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; depende del modelo base Krea 2 y de la precision usada. El adaptador en si ocupa unos 0,4 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; vendra determinada por los requisitos del modelo base Krea 2.
- Opciones de despliegue: no se documentan herramientas concretas (vLLM, llama.cpp, Ollama, TGI no aplican a un modelo de difusion); se asume carga mediante el stack de difusion que soporte Krea 2 y LoRA en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Acly/Krea2-Control | LoRA de control (FP16) | krea/Krea-2-Raw | krea-2-community-license | safetensors | Hugging Face |
| tori29umai/krea2-controlnet (`krea2-anythng`) | LoRA de control (original) | krea/Krea-2-Raw | no especificada en el repo original | safetensors (FP32) | Hugging Face |
| Krea 2 Raw | Modelo de difusion base | propio | krea-2-community-license | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta respaldada por Krea y puede diferir del LoRA original en matices visuales, aunque la diferencia medida es baja.
- Precision reducida: la conversion a FP16 introduce una diferencia media de 1,68/255 frente al original en FP32; en casos exigentes podria ser perceptible.
- Dependencia del modelo base: requiere Krea 2 (krea/Krea-2-Raw) y hereda sus limitaciones, sesgos y requisitos de hardware.
- Licencia restrictiva: sujeta a la Krea 2 Community License y a la politica de uso aceptable de Krea; conviene revisar ambas antes de un uso comercial.
- Licencia del original ambigua: el repositorio del LoRA original no especifica una licencia separada, lo que anade incertidumbre sobre la redistribucion.
- Sin datos de benchmarks ni de idiomas: no hay informacion publicada sobre calidad cuantitativa ni sobre cobertura linguistica de los prompts.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir resultados que no respeten fielmente el control o el prompt en composiciones complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Acly/Krea2-Control
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Repositorio original del LoRA: https://huggingface.co/tori29umai/krea2-controlnet
- Perfil del autor original: https://huggingface.co/tori29umai
- Licencia Krea 2 Community License: https://cdn.jsdelivr.net/gh/krea-ai/krea-2@db3984fbc6e13b34c0064990fc2d95ac64d00058/assets/hf_samples/LICENSE.pdf
- Politica de uso aceptable: https://www.krea.ai/krea-2-use-policy

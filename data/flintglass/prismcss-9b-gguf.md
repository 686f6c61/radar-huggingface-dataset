# flintglass/PrismCSS-9B-GGUF

## Resumen

PrismCSS-9B-GGUF es la version cuantizada en formato GGUF de PrismCSS-9B, un modelo de generacion de texto de 8.953.803.264 parametros (aproximadamente 9B) especializado en generacion de selectores CSS para tareas de web scraping y automatizacion con herramientas como Playwright. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo parte del checkpoint base flintglass/PrismCSS-9B y se ha ajustado sobre el dataset propio PrismCSS-Hard-Corpus, orientado a casos dificiles de seleccion de elementos del DOM. Segun la model card, alcanza un 76,60 % de All-3-DOM Pass@1 (+20,40 puntos respecto al base) con un 99,40 % de CSS valido, lo que lo convierte en una herramienta muy especifica para pipelines de scraping donde la fiabilidad del selector es critica.

Su relevancia practica radica en que combina un tamano manejable (cuantizacion Q4_K_M de 5,29 GB) con una especializacion clara y una licencia permisiva, lo que facilita su despliegue local via Ollama o llama.cpp en entornos donde no se puede depender de APIs externas o donde el coste por token es un factor limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no detallado en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada, 5,29 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un modelo de generacion de texto de aproximadamente 9B parametros. El modelo ha sido ajustado sobre el dataset flintglass/PrismCSS-Hard-Corpus, un corpus propio orientado a la generacion de selectores CSS en escenarios dificiles de scraping sobre estructuras DOM complejas.

La model card reporta que el ajuste produce una mejora de +20,40 puntos en All-3-DOM Pass@1 respecto al modelo base, alcanzando 76,60 %, y mantiene un 99,40 % de CSS valido. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto especializada en selectores CSS para localizar elementos en documentos HTML y arboles DOM.
- Generacion de codigo CSS valido en el 99,40 % de los casos segun la evaluacion del autor.
- Soporte de tareas de web scraping y automatizacion con Playwright, segun los tags del modelo.
- Razonamiento orientado a la seleccion de elementos en estructuras DOM complejas (All-3-DOM Pass@1 del 76,60 %).
- Conversacional: el tag `conversational` indica que el modelo puede mantener intercambios de tipo chat, aunque no se detalla el formato exacto de plantilla.
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama.
- No se documentan capacidades de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- **Web scraping automatizado de sitios con DOM complejo**: el modelo genera selectores CSS robustos para extraer datos de paginas con estructuras anidadas o cambiantes, aprovechando su entrenamiento especifico sobre el corpus Hard-Corpus y su tasa de CSS valido del 99,40 %.
- **Automatizacion de pruebas E2E con Playwright**: integrado en scripts de Playwright, el modelo puede proponer selectores para localizar botones, formularios o elementos dinamicos, reduciendo el mantenimiento manual de localizadores fragiles.
- **Generacion de localizadores en pipelines de CI/CD**: al ejecutarse localmente via Ollama o llama.cpp con una cuantizacion de 5,29 GB, puede incorporarse a pipelines que necesitan generar o reparar selectores sin depender de APIs externas.
- **Asistente de desarrollo para equipos de frontend y QA**: como chat local, ayuda a redactar selectores CSS complejos (pseudo-clases, combinadores, atributos) y a depurar los existentes en un flujo conversacional.
- **Extraccion de datos en entornos con requisitos de privacidad**: al ser Apache-2.0 y ejecutable en local, permite procesar HTML de sitios internos o sensibles sin enviar contenido a servicios de terceros.
- **Migracion y refactorizacion de selectores**: el modelo puede proponer alternativas a selectores obsoletos o fragiles cuando cambia el marcado de una pagina, comparando contra el DOM actual.
- **Generacion de fixtures de test**: a partir de fragmentos HTML, puede producir selectores de referencia para tests de integracion de aplicaciones web.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados sobre el dataset flintglass/PrismCSS-Hard-Corpus:

| Metrica | PrismCSS-9B-GGUF | Base (PrismCSS-9B) | Diferencia |
|---|---|---|---|
| All-3-DOM Pass@1 | 76,60 % | 56,20 % (inferido de +20,40 pts) | +20,40 pts |
| CSS valido | 99,40 % | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con la cuantizacion Q4_K_M (5,29 GB de pesos), se estima un uso de VRAM de entre 6 y 8 GB para contexto moderado, aunque la longitud de contexto no esta documentada.
- **GPU recomendadas**: cualquier GPU con al menos 8 GB de VRAM puede ejecutar la cuantizacion Q4_K_M; para mayor margen de contexto o velocidad, se recomiendan GPUs de 12-16 GB o superiores (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100).
- **Cabe en consumer GPU**: si, en GPUs consumer con 8 GB o mas de VRAM, como RTX 3060, RTX 4060 Ti 16 GB o RTX 4070.
- **Opciones de despliegue**: Ollama (comando documentado: `ollama run hf.co/flintglass/PrismCSS-9B-GGUF:Q4_K_M`), llama.cpp, y cualquier runtime compatible con GGUF.
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada; dependen del hardware y del contexto utilizado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de la misma categoria (especializados en generacion de selectores CSS para scraping) con datos verificables. Como referencia generica de modelos de ~9B en GGUF con licencia permisiva, se podrian considerar alternativas como Llama 3.1 8B Instruct o Qwen2.5 7B Instruct, pero no hay datos en la informacion disponible que permitan comparar su rendimiento en la tarea especifica de generacion de selectores CSS.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCSS-9B-GGUF | ~9B | no disponible | Selectores CSS / scraping | Apache-2.0 | GGUF en Hugging Face |
| Alternativas generalistas (~7-9B) | ~7-9B | variable | Generica | variable | no disponible en esta ficha |

## Limitaciones y advertencias

- **Idioma**: el modelo esta entrenado y etiquetado unicamente en ingles; su rendimiento en otros idiomas no esta documentado y puede degradarse.
- **Especializacion estrecha**: esta ajustado para generacion de selectores CSS y tareas de scraping; no es un modelo generalista y su rendimiento en tareas ajenas a su dominio no esta evaluado.
- **Riesgo de alucinacion**: como todo modelo generativo, puede producir selectores que sintacticamente sean validos pero que no coincidan con el DOM real; la tasa de CSS valido del 99,40 % no garantiza que el selector seleccione el elemento correcto.
- **Contexto no documentado**: se desconoce la longitud maxima de contexto, lo que limita la planificacion de despliegues con HTML extenso.
- **Cuantizacion unica**: solo se publica Q4_K_M; no hay versiones de mayor o menor precision para ajustar el equilibrio entre calidad y recursos.
- **Licencia Apache-2.0**: permisiva para uso comercial, pero conviene revisar las obligaciones de atribucion y conservacion de avisos.
- **Datos de entrenamiento no detallados**: no se especifica la composicion del corpus ni posibles sesgos derivados de las fuentes de HTML utilizadas.
- **Uso en produccion**: al ser un modelo de 9B cuantizado a 4 bits, puede presentar degradaciones frente al checkpoint base en tareas de razonamiento complejo; se recomienda validar contra el modelo sin cuantizar antes de desplegar.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismCSS-9B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCSS-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus

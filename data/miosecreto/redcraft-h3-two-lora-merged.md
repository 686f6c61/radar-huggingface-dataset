# miosecreto/redcraft-h3-two-lora-merged

## Resumen

RedCraft H3 (PenisV2 + VaginaV2 merged) es un checkpoint derivado de un modelo base denominado H3, publicado por el usuario miosecreto en Hugging Face. Se trata de un merge permanente del checkpoint base `DM-redcraftHybridH3Krea2dual_h3A2AREDBeta1.safetensors` (de `cerbcrowler/H3`) con dos adaptadores LoRA de la familia "minimax-h3": uno entrenado 60 epocas (strength 1.0) y otro 20 epocas (strength 1.0). El resultado es un unico fichero de pesos con la cuantizacion del original ya fusionada.

El checkpoint conserva el esquema de cuantizacion `int8_tensorwise` ConvRot group-256 en 200 proyecciones y almacenamiento BF16 en 8 proyecciones del token-refiner, lo que indica una arquitectura con atencion lineal o hibrida y un modulo de refinado de tokens. El repo ocupa 21 GB y esta marcado como privado (`private: true`) en la model card, con licencia "other" sin definir.

Su relevancia es limitada fuera de un nicho muy concreto: la model card no documenta tarea, idioma, contexto ni evaluacion, y el propio autor advierte de que se deben revisar las licencias y terminos del modelo base y de los adaptadores antes de redistribuir o cambiar la visibilidad. No hay descargas ni likes registrados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible; la presencia de "token-refiner" y "ConvRot" sugiere transformer hibrido o lineal, sin confirmar |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `int8_tensorwise` ConvRot group-256 (200 proyecciones) y BF16 (8 proyecciones del token-refiner) |
| Idiomas soportados | No disponible |
| Licencia | other (sin condiciones publicadas) |
| Formato de pesos | safetensors (21.0 GB de repo) |

## Arquitectura y entrenamiento

No se dispone de documentacion sobre la arquitectura interna del modelo base `DM-redcraftHybridH3Krea2dual_h3A2AREDBeta1.safetensors`. Los unicos indicios tecnicos son los nombres de los componentes: un diseño "Hybrid" (previsiblemente combinacion de atencion completa y lineal), un "token-refiner" con 8 proyecciones en BF16 y 200 proyecciones cuantizadas con `int8_tensorwise` ConvRot en grupos de 256. El sufijo "A2ARED" podria aludir a un esquema de atencion reducida o a un paso de RL/DPO, pero no esta confirmado en la informacion disponible.

El proceso de obtencion no implica entrenamiento nuevo: es un merge de pesos (pesos base + LoRA 1 al 100 % + LoRA 2 al 100 %). No se indica si los LoRA se fusionaron con `peft`, `mergekit` u otra herramienta, ni si hubo fusion secuencial o simultanea, ni si se aplico algun reescalado de rangos o normalizacion de escalas. Tampoco hay informacion sobre volumen de datos de entrenamiento, composicion del dataset ni numero de tokens.

## Capacidades

- No disponible. La model card no declara capacidades funcionales (generacion de texto, codigo, vision, tool calling, agentes o razonamiento multi-paso).
- El nombre de los adaptadores y la naturaleza del repo apuntan a un uso de generacion de imagen o video con contenido para adultos, pero no se documenta explicitamente.
- No se declara soporte multilingue ni modo de razonamiento.

## Casos de uso

- Evaluacion experimental de merges de LoRA: el checkpoint permite inspeccionar el efecto combinado de dos adaptadores de fuerza 1.0 sobre un mismo base sin reaplicarlos en tiempo de inferencia, lo que simplifica comparar resultados frente al base original.
- Despliegue en pipelines de un solo fichero: al estar los LoRA fusionados, se puede cargar un unico safetensors de 21 GB en lugar de gestionar base y adaptadores por separado, reduciendo la logica de carga en servidores de inferencia.
- Reproduccion de resultados de investigacion: sirve como referencia congelada para reproducir experimentos concretos de ajuste fino por LoRA sobre H3, dado que el merge esta fijado en un commit concreto.
- Pruebas de cuantizacion y compatibilidad: al mantener `int8_tensorwise` ConvRot group-256 en 200 proyecciones, el modelo se puede usar para validar que un motor de inferencia soporta ese esquema de cuantizacion sin degradar el modulo token-refiner en BF16.
- Base para segundos merges: es un punto de partida ya fusionado sobre el que se pueden aplicar nuevos adaptadores LoRA, reduciendo la profundidad de la cadena de fusiones.
- Auditoria de licencias y trazabilidad: el repositorio documenta las rutas exactas de los ficheros de origen, lo que facilita auditar procedencia de pesos antes de reutilizarlos internamente.
- Uso comercial: no recomendado con la informacion disponible, ya que la licencia es "other" sin terminos explicitos y el autor remite a las condiciones del modelo base y de los adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con un repo de 21,0 GB, la carga completa en BF16/INT8 requiere del orden de 21 GB de memoria de GPU o memoria unificada, mas el overhead de activaciones y del runtime (habitualmente varios GB adicionales).
- GPU recomendadas: A100 40 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB son las opciones comodas si se quiere margen para contexto largo.
- GPU de consumo: una RTX 4090 de 24 GB queda justo al limite y solo es viable con reduccion adicional del contexto o descarga parcial de capas; una GPU de 16 GB no puede cargar el checkpoint completo.
- Opciones de despliegue: no disponibles de forma confirmada; el soporte de `int8_tensorwise` ConvRot group-256 depende de que el runtime (vLLM, TGI, llama.cpp u otro) implemente ese esquema, por lo que hay que verificar compatibilidad antes de elegir motor. No se menciona ningun runtime en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no hay informacion sobre el modelo base H3 fuera de este repositorio, ni datos de rendimiento o licencia que permitan compararlo con alternativas de la misma categoria o tamano.

## Limitaciones y advertencias

- Licencia "other" sin condiciones publicadas; el autor advierte explicitamente de revisar las licencias del modelo base (`cerbcrowler/H3`) y de los adaptadores antes de redistribuir o cambiar la visibilidad del repo.
- El repositorio figura como privado en la model card, lo que restringe la distribucion y el uso publico.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Ausencia total de evaluacion: no hay benchmarks, ni pruebas de calidad, ni documentacion de sesgos.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible; se debe asumir el comportamiento del modelo base y de los datos usados en los LoRA, que no se documentan.
- Idiomas y contexto: no declarados; no se puede garantizar soporte multilingue ni longitudes de contexto concretas.
- Contenido sensible: el nombre de los adaptadores indica que el checkpoint esta orientado a contenido para adultos, lo que condiciona su uso en entornos de produccion y puede implicar obligaciones legales adicionales segun la jurisdiccion.
- El merge a fuerza 1.0 de ambos LoRA puede producir interferencias o degradacion respecto al base; no hay evaluacion que lo cuantifique.
- Al haber fusionado pesos cuantizados, no se puede separar facilmente el efecto de cada LoRA una vez cargado el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/miosecreto/redcraft-h3-two-lora-merged
- Modelo base citado: `cerbcrowler/H3` (fichero `DM-redcraftHybridH3Krea2dual_h3A2AREDBeta1.safetensors`) — no se facilita URL directa en la informacion disponible
- Adaptadores citados: `lora-PenisV2_minimax-h3_epoch60.safetensors` y `lora-Vagina_minimax-h3_epoch20.safetensors` — sin URL en la informacion disponible

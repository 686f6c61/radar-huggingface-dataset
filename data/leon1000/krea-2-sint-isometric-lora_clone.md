# Leon1000/Krea-2-Sint-Isometric-LoRA_Clone

## Resumen

Krea 2 Sint Isometric es un LoRA (adaptador de bajo rango) para el modelo de difusion text-to-image Krea 2 Turbo, desarrollado por el usuario Leon1000. Su funcion es especializar el modelo base en la generacion de assets de videojuego en vista isometrica 2:1, el formato que usan los juegos de tiles y los motores de estrategia, con estetica toon shading y contorno oscuro sobre fondo gris plano, listos para recortar e integrar en un mapa.

El adaptador resuelve un problema concreto: el modelo base Krea 2 tiende a ignorar la orientacion precisa del objeto. Sint Isometric permite controlar la direccion a la que mira el asset mediante frases como "facing bottom-right" o "facing bottom-left", y fuerza una composicion de un unico objeto por imagen con encuadre isometrico estandarizado. Esto lo hace util para pipelines de produccion de arte para gamedev, donde la consistencia de angulo y estilo es critica.

El repositorio ocupa 0,2 GB y contiene un unico archivo safetensors de 218 MB. Se distribuye bajo la licencia propietaria sint-fyi-model-license y esta pensado para usarse sobre Krea 2 Turbo con 10 pasos, sampler euler y CFG 1 a 1024x1024. El disparador es la palabra "sintiso", que debe ir acompanada de la frase descriptiva completa para que el estilo se aplique correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Krea 2 Turbo, modelo de difusion text-to-image |
| Parametros totales | no disponible (adaptador de 218 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; el archivo se distribuye en safetensors de 218 MB |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | sint-fyi-model-license (propietaria, enlazada en LICENSE.md) |
| Formato de pesos | safetensors (`krea-2-sint-isometric_krea-1-0.safetensors`) |

## Arquitectura y entrenamiento

Sint Isometric es un adaptador LoRA disenado para acoplarse sobre el modelo base Krea 2 Turbo mediante la libreria diffusers. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que modifican el comportamiento del modelo de difusion subyacente para sesgar la generacion hacia un dominio visual concreto: assets isometricos 2:1 de estilo toon. El archivo pesa 218 MB, coherente con un LoRA de rango moderado sobre un modelo de difusion de gran tamano.

La model card no detalla el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos ni si se aplicaron tecnicas de regularizacion o captions automaticos. Tampoco se especifica la version del modelo base sobre la que se entreno mas alla de la referencia a Krea 2 Turbo. La innovacion principal documentada es la capacidad de control direccional: el adaptador responde a frases de orientacion ("facing bottom-right", "facing bottom-left", "facing top-right", "facing top-left") que el modelo base tiende a ignorar, y fuerza un encuadre isometrico consistente con fondo gris plano y contorno oscuro.

## Capacidades

- Generacion de assets de videojuego en vista isometrica 2:1, un unico objeto por imagen.
- Control de la orientacion del asset mediante frases de direccion (bottom-right, bottom-left, top-right, top-left).
- Estilo toon shading con contorno oscuro y fondo gris plano, pensado para recorte y composicion sobre mapas.
- Cobertura de categorias variadas: edificios, props, vehiculos, personajes y criaturas (segun los ejemplos de la model card).
- Integracion con ComfyUI colocando el archivo en `models/loras` y cargandolo sobre Krea 2.
- Uso como API sin GPU a traves de Sapiens Sinteticos, con pago por llamada en USDC sobre Base mediante x402.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de generacion de imagen.
- Capacidades multilingues de prompt: no documentadas; los ejemplos estan en ingles.

## Casos de uso

- Produccion de tiles para juegos de estrategia o simulacion: el LoRA genera edificios y props isometricos 2:1 con orientacion controlada, listos para recortar sobre el fondo gris plano e incorporar a un tileset.
- Creacion de assets de personaje para RPG isometricos: un caballero, un mago o una criatura se generan en la direccion deseada con estilo toon consistente, lo que reduce el trabajo de retoque manual de angulo.
- Prototipado rapido de mapas: al fijar la orientacion con "facing bottom-left" o "facing bottom-right", se pueden generar variantes de un mismo asset para cubrir las cuatro direcciones de un mapa isometrico.
- Generacion de vehiculos y naves para juegos de gestion o sci-fi: la model card incluye ejemplos de camion de bomberos y lanzadera, utiles para catalogos de unidades.
- Integracion en pipelines de CI/CD de arte: mediante la API de Sapiens Sinteticos o ComfyUI, se pueden generar lotes de assets de forma automatizada a 0,05 USD por imagen, con el disparador incluido automaticamente.
- Creacion de contenido para marketplaces de assets: la salida estandarizada (fondo plano, contorno, vista 2:1) facilita la publicacion de packs de assets coherentes entre si.
- Pruebas de concepto de arte para gamedev: equipos pequenos pueden explorar direcciones visuales sin producir arte final, ajustando fuerza del LoRA entre 0,75 y 1,0 segun el grado de estilizacion deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ejecutarse sobre Krea 2 Turbo a 1024x1024, los requisitos son los del modelo base, no los del LoRA (218 MB adicionales).
- GPU recomendadas: no disponibles en la informacion proporcionada; depende del modelo base Krea 2 Turbo.
- Compatibilidad con GPU de consumo: no confirmada en la model card; el LoRA en si ocupa 218 MB, pero el modelo base determina el requisito real.
- Opciones de despliegue: ComfyUI (carpeta `models/loras`), libreria diffusers, y API gestionada de Sapiens Sinteticos sin necesidad de GPU.
- Latencia y throughput: no disponibles; la model card indica 10 pasos, sampler euler, CFG 1 y 1024x1024 como configuracion probada, pero no aporta tiempos.
- Coste via API: 0,05 USD por imagen en Sapiens Sinteticos, con pago por llamada en USDC sobre Base mediante x402 para agentes con wallet.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto/Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Sint Isometric LoRA | LoRA text-to-image | Krea 2 Turbo | 1024x1024 (probado) | sint-fyi-model-license (propietaria) | Hugging Face, Civitai, API Sapiens Sinteticos |
| Krea 2 Turbo (modelo base) | Modelo de difusion completo | no aplica | no disponible | no disponible en esta ficha | Hugging Face (krea/Krea-2-Turbo) |
| LoRAs isometricos genericos en Civitai | LoRA text-to-image | SDXL/SD1.5 u otros | variable | variable | Civitai |

No se dispone de datos de rendimiento comparativo entre Sint Isometric y otras alternativas; la comparativa se limita a tipo de modelo, base y licencia.

## Limitaciones y advertencias

- El disparador "sintiso" por si solo no aplica el estilo: es necesario incluir la frase completa ("sintiso, isometric 2:1 game asset of ..., facing ..., toon shading with a dark outline, plain gray background"). Un prompt como "sintiso, a cozy bakery" genera un escaparate normal con la palabra escrita en el cartel.
- A fuerza 1.0 el angulo y el estilo son mas estrictos, pero los colores se vuelven mas apagados; la model card recomienda 0,75 como valor por defecto.
- La licencia sint-fyi-model-license es propietaria y no se detallan en la informacion disponible las restricciones exactas para uso comercial; hay que consultar LICENSE.md antes de usarlo en produccion.
- No hay documentacion sobre sesgos del adaptador ni sobre el dataset de entrenamiento, por lo que no se puede evaluar su comportamiento en categorias no cubiertas por los ejemplos.
- Riesgo de alucinacion visual: al ser un modelo generativo de imagen, puede producir geometria incoherente o detalles incorrectos en assets complejos, especialmente con fuerza baja.
- El modelo esta pensado para un unico objeto por imagen con fondo gris plano; no es adecuado para escenas completas ni para composiciones con multiples elementos.
- Solo se documentan prompts en ingles; el comportamiento con prompts en castellano no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Leon1000/Krea-2-Sint-Isometric-LoRA_Clone
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina en Civitai: https://civitai.com/models/3054567
- API Sapiens Sinteticos (precios): https://www.sapiensinteticos.com/en/api-pricing
- Endpoint x402: https://www.sapiensinteticos.com/api/x402/v1/styles/krea-2-sint-isometric
